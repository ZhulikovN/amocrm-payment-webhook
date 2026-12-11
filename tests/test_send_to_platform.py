import asyncio
import hashlib
import hmac
import json
import logging
import sys
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).parent.parent))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

API_SECRET_KEY = "fba089e027a98c7"
PLATFORM_URL = "https://api.el-ed.ru"


async def test_send_to_platform():
    """
    Тест полной интеграции с платформой.

    Берём данные из реального запроса (из логов), меняем курс с 2к26 на 2к27,
    применяем ту же фильтрацию что в platform_client.py (исключаем None и пустые строки),
    считаем HMAC и отправляем напрямую на платформу.
    """

    # Данные из реального запроса в логах (last_name пустой — будет отфильтрован)
    payload = {
        "courses": [
            {
                "name": "Годовой 2к27 ЕГЭ 11 класс Стандарт",  # было: Годовой 2к26 ЕГЭ Стандарт 11 класс
                "subject_designation": "social",
                "cost": 55490,
                "months": 1,
            }
        ],
        "first_name": "el_starsh",
        "last_name": "",           # пустой — фильтруется ниже
        "email": "starshinovamm@gmail.com",
        "phone": "89164187079",
        "class": 11,
        "amount": 55490,
        "telegram_id": "5143520200",
    }

    # Фильтрация: убираем None и пустые строки (как в platform_client.py)
    payload_filtered = {k: v for k, v in payload.items() if v is not None and v != ""}

    body_str = json.dumps(payload_filtered, separators=(",", ":"), ensure_ascii=False)

    signature = hmac.new(
        API_SECRET_KEY.encode("utf-8"),
        body_str.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()

    headers = {
        "X-API-KEY": signature,
        "Content-Type": "application/json",
    }

    endpoint = f"{PLATFORM_URL}/api/amo/payment/callback"

    logger.info("=" * 80)
    logger.info("ТЕСТ ОТПРАВКИ НА ПЛАТФОРМУ")
    logger.info("=" * 80)
    logger.info("Endpoint: %s", endpoint)
    logger.info("Payload (после фильтрации):")
    logger.info(json.dumps(payload_filtered, ensure_ascii=False, indent=2))
    logger.info("Body string для HMAC:\n%s", body_str)
    logger.info("X-API-KEY: %s", signature)
    logger.info("=" * 80)

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                endpoint,
                headers=headers,
                content=body_str,
            )

        logger.info("=" * 80)
        logger.info("ОТВЕТ ОТ ПЛАТФОРМЫ:")
        logger.info("Status code: %s", response.status_code)
        logger.info("Response body: %s", response.text)
        logger.info("=" * 80)

        if response.status_code == 200:
            logger.info("[OK] Запрос выполнен успешно")
            return True
        else:
            logger.error("[FAIL] Платформа вернула ошибку: %s", response.status_code)
            return False

    except Exception as e:
        logger.error("[ERROR] Ошибка при отправке: %s", e)
        return False


if __name__ == "__main__":
    success = asyncio.run(test_send_to_platform())
    sys.exit(0 if success else 1)
