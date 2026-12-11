"""Тесты подбора названия курса по списку курсов платформы."""

import pytest

from app.services.course_resolver import resolve_course_name
from app.services.mapper import PaymentPayloadMapper
from app.services.platform_courses import CoursesCatalog, PlatformCoursesClient
from app.settings import settings

# Ответ GET /api/amo/courses-data от 11.12.2026 (поля course_names и package_types)
COURSE_NAMES = [
    "Математика 8 класс 2027 Базовый",
    "Математика 7 класс 2027 Базовый",
    "Русский язык 7 класс Базовый",
    "Русский язык 8 класс Базовый",
    "Математика 6 класс 2027 Базовый",
    "Физика 8 класс Контроль+",
    "Физика 8 класс Базовый",
    "Русский язык 8 класс Контроль+",
    "Русский язык 7 класс Контроль+",
    "Математика 8 класс 2027 Контроль+",
    "Математика 7 класс 2027 Контроль+",
    "Математика 6 класс 2027 Контроль+",
    "История 7 класс Базовый",
    "История 7 класс Контроль+",
    "История 8 класс Базовый",
    "История 8 класс Контроль+",
    "Погоня 2к27 ЕГЭ 11 класс",
    "Погоня 2к27 ЕГЭ 10 класс",
    "Погоня 2к27 ОГЭ",
    "Параллельная программа",
    "Полугодовой 2к27 ОГЭ",
]
PACKAGE_TYPES = ["Стандарт", "Премиум", "Самостоятельный"]

CATALOG = CoursesCatalog(course_names=COURSE_NAMES, package_types=PACKAGE_TYPES)


def resolve(
    description: str,
    class_number: int | None = None,
    tariff: str | None = None,
    subject: str | None = None,
) -> str:
    """Подобрать курс по списку платформы (subject задаётся только для средней школы)."""
    return resolve_course_name(description, COURSE_NAMES, PACKAGE_TYPES, class_number, tariff, subject)


class TestDirectAndPackageNames:
    """Позиции, совпадающие с курсами платформы."""

    @pytest.mark.parametrize(
        ("description", "expected"),
        [
            ("Погоня 2к27 ЕГЭ 11 класс Стандарт", "Погоня 2к27 ЕГЭ 11 класс"),
            ("Погоня 2к27 ЕГЭ 11 класс Премиум", "Погоня 2к27 ЕГЭ 11 класс"),
            ("Погоня 2к27 ЕГЭ 11 класс Самостоятельный", "Погоня 2к27 ЕГЭ 11 класс"),
            ("Погоня 2к27 ЕГЭ 10 класс Стандарт", "Погоня 2к27 ЕГЭ 10 класс"),
            ("Погоня 2к27 ЕГЭ 10 класс Самостоятельный", "Погоня 2к27 ЕГЭ 10 класс"),
            ("Погоня 2к27 ОГЭ Премиум", "Погоня 2к27 ОГЭ"),
            ("Погоня 2к27 ОГЭ Стандарт", "Погоня 2к27 ОГЭ"),
            ("Полугодовой 2к27 ОГЭ", "Полугодовой 2к27 ОГЭ"),
            ("Параллельная программа 2к27", "Параллельная программа"),
        ],
    )
    def test_resolve(self, description: str, expected: str) -> None:
        """Название позиции превращается в название курса платформы."""
        assert resolve(description) == expected

    def test_ignores_case_and_extra_spaces(self) -> None:
        """Регистр и лишние пробелы не мешают."""
        assert resolve("  погоня 2К27  огэ   стандарт ") == "Погоня 2к27 ОГЭ"


class TestMiddleSchool:
    """Курсы средней школы: предмет, класс и тариф берутся из сделки, название позиции не важно."""

    @pytest.mark.parametrize(
        ("subject", "class_number", "tariff", "expected"),
        [
            ("Математика", 8, "Контроль+", "Математика 8 класс 2027 Контроль+"),
            ("Математика", 7, "Контроль+", "Математика 7 класс 2027 Контроль+"),
            ("Математика", 6, "Контроль+", "Математика 6 класс 2027 Контроль+"),
            ("Математика", 8, "Базовый", "Математика 8 класс 2027 Базовый"),
            ("Русский язык", 7, "Базовый", "Русский язык 7 класс Базовый"),
            ("Русский язык", 8, "Контроль+", "Русский язык 8 класс Контроль+"),
            ("Физика", 8, "Базовый", "Физика 8 класс Базовый"),
            ("История", 7, "Контроль+", "История 7 класс Контроль+"),
            ("История", 8, "Базовый", "История 8 класс Базовый"),
        ],
    )
    def test_resolve(self, subject: str, class_number: int, tariff: str, expected: str) -> None:
        """Предмет + класс + тариф дают курс платформы."""
        assert resolve("Любое название позиции", class_number, tariff, subject) == expected

    @pytest.mark.parametrize("description", ["Математика 8 класс 2к26", "СШ - Математика 2к27", "Математика 7 класс 2к26"])
    def test_position_name_does_not_matter(self, description: str) -> None:
        """Название позиции счёта не влияет на выбор курса средней школы."""
        assert resolve(description, 8, "Базовый", "Математика") == "Математика 8 класс 2027 Базовый"

    def test_every_platform_middle_school_course_is_reachable(self) -> None:
        """Все 16 курсов средней школы с платформы можно получить из позиции счёта."""
        subjects = ["Математика", "Русский язык", "Физика", "История"]
        reached = set()
        for course in COURSE_NAMES:
            if course.endswith(("Базовый", "Контроль+")):
                subject = next(name for name in subjects if course.startswith(name))
                class_number = int(course.split(" класс")[0].split()[-1])
                tariff = course.split()[-1]
                reached.add(resolve("-", class_number, tariff, subject))
        assert len(reached) == 16

    def test_no_class_raises_error(self) -> None:
        """Без класса сделки курс не подобрать."""
        with pytest.raises(ValueError, match="не определён класс"):
            resolve("-", None, "Базовый", "Математика")

    def test_no_tariff_raises_error(self) -> None:
        """Без тарифа сделки курс не подобрать."""
        with pytest.raises(ValueError, match="не заполнен тариф"):
            resolve("-", 8, None, "Математика")

    def test_no_such_course_raises_error(self) -> None:
        """Физика 7 класса на платформе нет."""
        with pytest.raises(ValueError, match="нет курса в списке курсов платформы"):
            resolve("-", 7, "Базовый", "Физика")


class TestUnknownCourses:
    """Позиции, которых нет на платформе."""

    @pytest.mark.parametrize(
        "description",
        [
            "Годовой курс 2к27 ЕГЭ 11 класс",
            "Годовой курс 2к26 ЕГЭ 10 класс",
            "Марафон 2к26 ЕГЭ",
            "Весенний курс 2к26 ОГЭ",
            "Полугодовой 2к26 11 класс",
            "7 месяцев 2к26 - 10 класс",
            "Скорая помощь 2к26 10 класс",
        ],
    )
    def test_old_courses_raise_error(self, description: str) -> None:
        """Старые позиции каталога дают понятную ошибку, а не уходят на платформу."""
        with pytest.raises(ValueError, match="не найден в списке курсов платформы"):
            resolve(description)

    def test_error_contains_similar_courses(self) -> None:
        """В ошибке есть подсказка с похожими курсами платформы."""
        with pytest.raises(ValueError, match="Погоня 2к27 ЕГЭ 11 класс"):
            resolve("Погоня 2к27 ЕГЭ 11 кл")


class TestMapperBuildsCourses:
    """Сборка курсов в маппере."""

    def test_pogonya_and_middle_school(self) -> None:
        """Погоня и средняя школа собираются из позиций счёта, предмета и тарифа сделки."""
        mapper = PaymentPayloadMapper()

        courses = mapper._build_courses(  # pylint: disable=protected-access
            items=[
                {"description": "Погоня 2к27 ЕГЭ 11 класс Премиум", "unit_price": 5000, "quantity": 2},
                {"description": "СШ - Математика 2к27", "unit_price": 3000, "quantity": 1},
            ],
            subjects_enum_ids=[settings.AMO_SUBJECT_BIOLOGY_GELYA, settings.AMO_SUBJECT_MATH_8],
            catalog=CATALOG,
            class_number=8,
            tariff_id=settings.AMO_COURSE_KONTROL_PLUS,
        )

        assert [c.model_dump() for c in courses] == [
            {"name": "Погоня 2к27 ЕГЭ 11 класс", "subject_designation": "biology2", "cost": 5000, "months": 2},
            {"name": "Математика 8 класс 2027 Контроль+", "subject_designation": "middle_math", "cost": 3000, "months": 1},
        ]

    def test_old_position_with_middle_school_subject(self) -> None:
        """Сделка 41871685: позиция 'Математика 8 класс 2к26', предмет Математика 8, класс 8, тариф Базовый."""
        mapper = PaymentPayloadMapper()

        courses = mapper._build_courses(  # pylint: disable=protected-access
            items=[{"description": "Математика 8 класс 2к26", "unit_price": 3000, "quantity": 1}],
            subjects_enum_ids=[settings.AMO_SUBJECT_MATH_8],
            catalog=CATALOG,
            class_number=8,
            tariff_id=settings.AMO_COURSE_BAZOVYY,
        )

        assert [c.model_dump() for c in courses] == [
            {"name": "Математика 8 класс 2027 Базовый", "subject_designation": "middle_math", "cost": 3000, "months": 1},
        ]

    def test_non_middle_school_subject_uses_position_name(self) -> None:
        """Для предмета не из средней школы курс определяется по названию позиции, даже если тариф Базовый."""
        mapper = PaymentPayloadMapper()

        with pytest.raises(ValueError, match="не найден в списке курсов платформы"):
            mapper._build_courses(  # pylint: disable=protected-access
                items=[{"description": "Математика 8 класс 2к26", "unit_price": 1, "quantity": 1}],
                subjects_enum_ids=[settings.AMO_SUBJECT_BIOLOGY_GELYA],
                catalog=CATALOG,
                class_number=8,
                tariff_id=settings.AMO_COURSE_BAZOVYY,
            )

    def test_items_and_subjects_count_mismatch(self) -> None:
        """Количество позиций и предметов должно совпадать."""
        mapper = PaymentPayloadMapper()

        with pytest.raises(ValueError, match="не совпадает"):
            mapper._build_courses(  # pylint: disable=protected-access
                items=[{"description": "Полугодовой 2к27 ОГЭ", "unit_price": 1, "quantity": 1}],
                subjects_enum_ids=[settings.AMO_SUBJECT_BIOLOGY_GELYA, settings.AMO_SUBJECT_MATH_8],
                catalog=CATALOG,
                class_number=9,
            )


class TestParseCoursesData:
    """Разбор ответа courses-data."""

    def test_parse(self) -> None:
        """Из ответа берутся course_names и package_types."""
        catalog = PlatformCoursesClient._parse(  # pylint: disable=protected-access
            {"data": {"course_names": COURSE_NAMES, "package_types": PACKAGE_TYPES, "subjects": {}}}
        )
        assert catalog.course_names == COURSE_NAMES
        assert catalog.package_types == PACKAGE_TYPES

    def test_parse_empty_course_names_raises_error(self) -> None:
        """Пустой список курсов считается ошибкой."""
        with pytest.raises(ValueError, match="пустой список"):
            PlatformCoursesClient._parse({"data": {"course_names": [], "package_types": PACKAGE_TYPES}})  # pylint: disable=protected-access
