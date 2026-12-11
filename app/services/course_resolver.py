"""Подбор названия курса для платформы по названию позиции счёта из amoCRM."""

import difflib

# Названия позиций счёта в amoCRM, которые отличаются от названия курса на платформе.
# Ключ: название позиции счёта, значение: название курса из course_names платформы.
COURSE_NAME_ALIASES: dict[str, str] = {
    "Параллельная программа 2к27": "Параллельная программа",
}


def _normalize(text: str) -> str:
    """Привести строку к виду для сравнения: единые тире, пробелы и регистр."""
    text = text.replace("–", "-").replace("—", "-")
    return " ".join(text.split()).casefold()


def resolve_course_name(  # pylint: disable=too-many-arguments
    description: str,
    course_names: list[str],
    package_types: list[str],
    class_number: int | None = None,
    middle_school_tariff: str | None = None,
    middle_school_subject: str | None = None,
) -> str:
    """
    Найти курс платформы для позиции счёта.

    Правила:
    0. Если предмет сделки относится к средней школе (передан middle_school_subject), название позиции
       не используется: курс выбирается по предмету, классу сделки и тарифу (Базовый или Контроль+),
       например «Математика 8 класс 2027 Базовый».
    1. Название позиции совпадает с названием курса платформы (с учётом алиасов).
    2. Название позиции оканчивается на тариф из package_types («Погоня 2к27 ОГЭ Стандарт»).
       Тариф отбрасывается: платформа ждёт название курса как в course_names.

    Args:
        description: Название позиции счёта из amoCRM
        course_names: Актуальные названия курсов платформы
        package_types: Актуальные тарифы платформы (Стандарт, Премиум, Самостоятельный)
        class_number: Класс из сделки (нужен для средней школы)
        middle_school_tariff: Тариф средней школы в написании платформы (нужен для средней школы)
        middle_school_subject: Предмет средней школы в названии курса платформы («Математика», «Физика»...);
            передаётся, если предмет сделки относится к средней школе

    Returns:
        str: Название курса точно как на платформе

    Raises:
        ValueError: Если курс не найден или данных сделки недостаточно
    """
    if middle_school_subject:
        return _resolve_middle_school(description, middle_school_subject, course_names, class_number, middle_school_tariff)

    by_normalized = {_normalize(name): name for name in course_names}
    aliases = {_normalize(src): _normalize(dst) for src, dst in COURSE_NAME_ALIASES.items()}
    normalized = _normalize(description)

    candidates = [normalized]
    for package_type in package_types:
        suffix = f" {_normalize(package_type)}"
        if normalized.endswith(suffix):
            candidates.append(normalized[: -len(suffix)].strip())

    for candidate in candidates:
        candidate = aliases.get(candidate, candidate)
        if candidate in by_normalized:
            return by_normalized[candidate]

    close = difflib.get_close_matches(normalized, list(by_normalized), n=3, cutoff=0.5)
    hint = f" Похожие курсы платформы: {', '.join(by_normalized[c] for c in close)}." if close else ""
    raise ValueError(f"Курс '{description}' не найден в списке курсов платформы.{hint}")


def _resolve_middle_school(
    description: str,
    subject: str,
    course_names: list[str],
    class_number: int | None,
    tariff: str | None,
) -> str:
    """Подобрать курс средней школы по предмету, классу и тарифу сделки."""
    if class_number is None:
        raise ValueError(f"Для позиции '{description}' не определён класс сделки")
    if not tariff:
        raise ValueError(f"Для позиции '{description}' не заполнен тариф сделки (нужен Базовый или Контроль+)")

    subject = _normalize(subject)

    class_marker = f" {class_number} класс"
    tariff_suffix = f" {_normalize(tariff)}"

    matches = [
        name
        for name in course_names
        if _normalize(name).startswith(f"{subject} ")
        and class_marker in _normalize(name)
        and _normalize(name).endswith(tariff_suffix)
    ]

    if len(matches) == 1:
        return matches[0]

    if not matches:
        raise ValueError(
            f"Для позиции '{description}' (класс {class_number}, тариф {tariff}) нет курса в списке курсов платформы"
        )

    raise ValueError(
        f"Для позиции '{description}' (класс {class_number}, тариф {tariff}) найдено несколько курсов: "
        f"{', '.join(matches)}"
    )
