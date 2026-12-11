"""Справочник актуальных курсов платформы (GET /api/amo/courses-data)."""

import asyncio
import hashlib
import hmac
import json
import logging
import time
from dataclasses import dataclass

import httpx
from tenacity import (
    AsyncRetrying,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from app.settings import settings

logger = logging.getLogger(__name__)

COURSES_DATA_ENDPOINT = "/api/amo/courses-data"


@dataclass(frozen=True)
class CoursesCatalog:
    """Актуальные курсы и тарифы платформы."""

    course_names: list[str]
    package_types: list[str]


class PlatformCoursesClient:
    """
    Клиент справочника курсов платформы.

    Справочник кэшируется в памяти процесса на PLATFORM_COURSES_CACHE_TTL_SECONDS секунд.
    Если обновить не удалось, используется последний успешно полученный справочник.
    """

    _cache: CoursesCatalog | None = None
    _cache_time: float = 0.0
    _lock: asyncio.Lock | None = None

    @classmethod
    def _get_lock(cls) -> asyncio.Lock:
        if cls._lock is None:
            cls._lock = asyncio.Lock()
        return cls._lock

    @classmethod
    def reset_cache(cls) -> None:
        """Сбросить кэш (нужно в тестах)."""
        cls._cache = None
        cls._cache_time = 0.0

    async def get_catalog(self) -> CoursesCatalog:
        """
        Получить справочник курсов платформы.

        Returns:
            CoursesCatalog: Актуальные названия курсов и тарифов

        Raises:
            Exception: Если справочник не удалось получить и в кэше его нет
        """
        async with self._get_lock():
            cls = type(self)
            now = time.monotonic()

            if cls._cache is not None and now - cls._cache_time < settings.PLATFORM_COURSES_CACHE_TTL_SECONDS:
                return cls._cache

            try:
                catalog = await self._fetch()
            except Exception as exc:  # pylint: disable=broad-except
                if cls._cache is not None:
                    logger.warning("Не удалось обновить справочник курсов платформы (%s), используем кэш", exc)
                    return cls._cache
                raise

            cls._cache = catalog
            cls._cache_time = now
            logger.info(
                "Справочник курсов платформы обновлён: курсов=%s, тарифов=%s",
                len(catalog.course_names),
                len(catalog.package_types),
            )
            return catalog

    async def _fetch(self) -> CoursesCatalog:
        """Запросить справочник у платформы."""
        url = f"{settings.PLATFORM_URL}{COURSES_DATA_ENDPOINT}"
        headers = {"X-API-KEY": self._generate_signature()}

        async for attempt in AsyncRetrying(
            stop=stop_after_attempt(settings.MAX_RETRY_ATTEMPTS),
            wait=wait_exponential(multiplier=1, min=1, max=10),
            retry=retry_if_exception_type((httpx.HTTPStatusError, httpx.RequestError)),
            reraise=True,
        ):
            with attempt:
                async with httpx.AsyncClient(timeout=15.0) as client:
                    response = await client.get(url, headers=headers)
                    response.raise_for_status()
                    return self._parse(response.json())

        raise RuntimeError("Не удалось получить справочник курсов платформы")

    @staticmethod
    def _parse(body: dict) -> CoursesCatalog:
        """Разобрать ответ courses-data."""
        data = body.get("data") or {}
        course_names = data.get("course_names") or []
        package_types = data.get("package_types") or []

        if not course_names:
            raise ValueError("Платформа вернула пустой список course_names")

        return CoursesCatalog(
            course_names=[str(name) for name in course_names],
            package_types=[str(name) for name in package_types],
        )

    @staticmethod
    def _generate_signature() -> str:
        """HMAC SHA256 от пустого массива `[]` (так платформа проверяет GET-запросы)."""
        message = json.dumps([], separators=(",", ":")).encode("utf-8")
        return hmac.new(
            settings.API_SECRET_KEY.encode("utf-8"),
            message,
            hashlib.sha256,
        ).hexdigest()
