import logging

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Настройки приложения для интеграции amoCRM → Платформа."""

    AMO_BASE_URL: str = Field(
        ...,
        description="Базовый URL amoCRM аккаунта",
    )

    AMO_LONG_LIVE_TOKEN: str = Field(
        ...,
        description="Долгосрочный токен для доступа к API amoCRM",
    )

    PLATFORM_URL: str = Field(
        ...,
        description="URL платформы для отправки webhook",
    )

    API_SECRET_KEY: str = Field(
        ...,
        description="Секретный ключ для формирования HMAC SHA256 подписи",
    )

    AMO_SUBJECT_OBSHCHESTVO: int = Field(
        ...,
        description="ID значения 'Обществознание' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_ENGLISH: int = Field(
        ...,
        description="ID значения 'Английский язык' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_HISTORY: int = Field(
        ...,
        description="ID значения 'История' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_RUSSIAN: int = Field(
        ...,
        description="ID значения 'Русский' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_PHYSICS: int = Field(
        ...,
        description="ID значения 'Физика' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_CHEMISTRY: int = Field(
        ...,
        description="ID значения 'Химия' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_LITERATURE: int = Field(
        ...,
        description="ID значения 'Литература' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_MATH_PROF_MASHA: int = Field(
        ...,
        description="ID значения 'Профиль Маша' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_MATH_BASE: int = Field(
        ...,
        description="ID значения 'Математика (база)' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_BIOLOGY_ZHENYA: int = Field(
        ...,
        description="ID значения 'Биология (Женя)' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_BIOLOGY_GELYA: int = Field(
        ...,
        description="ID значения 'Биология (Геля)' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_INFORMATICS: int = Field(
        ...,
        description="ID значения 'Информатика' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_MATH_PROF_SASHA: int = Field(
        ...,
        description="ID значения 'Профиль Саша' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_MATH_7_8: int = Field(
        ...,
        description="ID значения 'Математика 6 класс' в поле 'Предмет' (историческое имя настройки)",
    )

    AMO_SUBJECT_MATH_7: int = Field(
        ...,
        description="ID значения 'Математика 7 класс' в поле 'Предмет'",
    )

    AMO_SUBJECT_MATH_8: int = Field(
        ...,
        description="ID значения 'Математика 8 класс' в поле 'Предмет'",
    )

    AMO_SUBJECT_RUSSIAN_8: int = Field(
        ...,
        description="ID значения 'Русский 8 класс' в поле 'Предмет'",
    )

    AMO_SUBJECT_HISTORY_8: int = Field(
        ...,
        description="ID значения 'История 8 класс' в поле 'Предмет'",
    )

    AMO_SUBJECT_MATH_OGE: int = Field(
        ...,
        description="ID значения 'Математика ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_RUSSIAN_OGE: int = Field(
        ...,
        description="ID значения 'Русский язык | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_RUSSIAN_MIDDLE: int = Field(
        ...,
        description="ID значения 'Русский 7 класс' в поле 'Предмет' (историческое имя настройки)",
    )

    AMO_SUBJECT_PHYSICS_MIDDLE: int = Field(
        ...,
        description="ID значения 'Физика 8 класс' в поле 'Предмет' (историческое имя настройки)",
    )

    AMO_SUBJECT_HISTORY_OGE: int = Field(
        ...,
        description="ID значения 'История | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_BIOLOGY_OGE: int = Field(
        ...,
        description="ID значения 'Биология | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_SOCIAL_OGE: int = Field(
        ...,
        description="ID значения 'Обществознание | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_INFORMATICS_OGE: int = Field(
        ...,
        description="ID значения 'Информатика | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_BIOLOGY_GLEB: int = Field(
        ...,
        description="ID значения 'Биология | Глеб' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_MATH_PROF_ILYAS: int = Field(
        ...,
        description="ID значения 'Математика | Профиль | Ильяс' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_GEOGRAPHY_OGE: int = Field(
        ...,
        description="ID значения 'География | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_GEOGRAPHY: int = Field(
        ...,
        description="ID значения 'География' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_PHYSICS_OGE: int = Field(
        ...,
        description="ID значения 'Физика | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_CHEMISTRY_OGE: int = Field(
        ...,
        description="ID значения 'Химия | ОГЭ' в поле 'Какой предмет выбрал'",
    )

    AMO_SUBJECT_HISTORY_MIDDLE: int = Field(
        ...,
        description="ID значения 'История 7 класс' в поле 'Предмет' (историческое имя настройки)",
    )

    AMO_CLASS_YOUNGER_9: int = Field(
        ...,
        description="ID значения 'Младше 9 класса' в поле 'В каком классе учится'",
    )

    AMO_CLASS_9: int = Field(
        ...,
        description="ID значения '9 класс' в поле 'В каком классе учится'",
    )

    AMO_CLASS_10: int = Field(
        ...,
        description="ID значения '10 класс' в поле 'В каком классе учится'",
    )

    AMO_CLASS_11: int = Field(
        ...,
        description="ID значения '11 класс' в поле 'В каком классе учится'",
    )

    AMO_CLASS_UNIVERSITY: int = Field(
        ...,
        description="ID значения 'Университет' в поле 'В каком классе учится'",
    )

    AMO_CLASS_NOT_STUDENT: int = Field(
        ...,
        description="ID значения 'Не ученик' в поле 'В каком классе учится'",
    )

    AMO_CLASS_7: int = Field(
        ...,
        description="ID значения '7 класс' в поле 'В каком классе учится'",
    )

    AMO_CLASS_8: int = Field(
        ...,
        description="ID значения '8 класс' в поле 'В каком классе учится'",
    )

    AMO_CLASS_5_6: int = Field(
        ...,
        description="ID значения '5-6 класс' в поле 'В каком классе учится'",
    )

    AMO_CLASS_5: int = Field(
        ...,
        description="ID значения '5 класс' в поле 'В каком классе учится'",
    )

    AMO_CLASS_6: int = Field(
        ...,
        description="ID значения '6 класс' в поле 'В каком классе учится'",
    )

    AMO_COURSE_STANDART: int = Field(
        ...,
        description="ID значения 'Стандарт' в поле 'Какой курс куплен'",
    )

    AMO_COURSE_SAMOSTOYATELNYY: int = Field(
        ...,
        description="ID значения 'Самостоятельный' в поле 'Какой курс куплен'",
    )

    AMO_COURSE_PRO: int = Field(
        ...,
        description="ID значения 'ПРО' в поле 'Какой курс куплен'",
    )

    AMO_COURSE_BAZOVYY: int = Field(
        ...,
        description="ID значения 'Базовый' в поле 'Какой курс куплен'",
    )

    AMO_COURSE_PREMIUM: int = Field(
        ...,
        description="ID значения 'Премиум' в поле 'Какой курс куплен'",
    )

    AMO_COURSE_KONTROL_PLUS: int = Field(
        ...,
        description="ID значения 'Контроль \"+\"' в поле 'Тариф' (810461)",
    )

    AMO_LEAD_FIELD_PAYMENT_LINK: int = Field(
        ...,
        description="ID поля 'Ссылка на оплату обучения' в сделке (содержит td=telegram_id в новом формате)",
    )

    AMO_LEAD_FIELD_CLASS: int = Field(
        ...,
        description="ID поля 'В каком классе учится' в сделке (select)",
    )

    AMO_LEAD_FIELD_WORDPRESS_CLASS: int = Field(
        ...,
        description="ID поля 'wordpress_class' в сделке (textarea, fallback для класса)",
    )

    AMO_LEAD_FIELD_COURSES_COUNT: int = Field(
        ...,
        description="ID поля 'Купленных курсов' в сделке (numeric)",
    )

    AMO_LEAD_FIELD_SUBJECTS: int = Field(
        ...,
        description="ID поля 'Какой предмет выбрал' в сделке (multiselect)",
    )

    AMO_LEAD_FIELD_DIRECTION: int = Field(
        ...,
        description="ID поля 'Направление курса' в сделке",
    )

    AMO_LEAD_FIELD_PURCHASED_COURSE: int = Field(
        ...,
        description="ID поля 'Тариф' (раньше 'Какой курс куплен') в сделке",
    )

    CREATE_LEAD_IF_NOT_FOUND: bool = Field(
        default=False,
        description="Создавать ли новую сделку, если не найдена существующая",
    )

    PLATFORM_COURSES_CACHE_TTL_SECONDS: int = Field(
        default=3600,
        description="Сколько секунд хранить в памяти справочник курсов платформы (courses-data)",
    )

    MAX_RETRY_ATTEMPTS: int = Field(
        default=3,
        description="Максимальное количество попыток повторной отправки при ошибке",
    )

    RETRY_DELAY_SECONDS: int = Field(
        default=300,
        description="Задержка между попытками повторной отправки (в секундах)",
    )

    LOG_LEVEL: str = Field(
        default="INFO",
        description="Уровень логирования (DEBUG, INFO, WARNING, ERROR)",
    )

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore",
    }

    @property
    def log_level_value(self) -> int:
        """Возвращает числовой уровень логирования для logging.basicConfig."""
        return getattr(logging, self.LOG_LEVEL.upper(), logging.INFO)


settings = Settings()  # type: ignore[call-arg]
