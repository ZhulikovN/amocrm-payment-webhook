"""Тесты для маппинга предметов, классов и тарифов из amoCRM."""

import pytest

from app.config.subject_mapping import (
    get_class_mapping,
    get_middle_school_subjects,
    get_middle_school_tariff_names,
    get_subject_mapping,
    map_class_to_number,
    map_subject_to_designation,
)
from app.settings import settings

# enum_id значения 'Литература | ОГЭ' в поле 'Предмет': код платформы для него пока не известен
LITERATURE_OGE_ENUM_ID = 1382597


class TestGetSubjectMapping:
    """Тесты для функции get_subject_mapping."""

    def test_mapping_contains_all_subjects(self) -> None:
        """Маппинг содержит 33 предмета (16 ЕГЭ, 9 ОГЭ, 8 средней школы)."""
        assert len(get_subject_mapping()) == 33

    def test_mapping_keys_are_integers(self) -> None:
        """Ключи маппинга - целые числа (ID из amoCRM)."""
        for key in get_subject_mapping():
            assert isinstance(key, int)

    def test_mapping_values_are_strings(self) -> None:
        """Значения маппинга - строки (subject_designation)."""
        for value in get_subject_mapping().values():
            assert isinstance(value, str)


class TestMapSubjectToDesignation:
    """Тесты для функции map_subject_to_designation."""

    @pytest.mark.parametrize(
        ("enum_id", "designation"),
        [
            (settings.AMO_SUBJECT_OBSHCHESTVO, "social"),
            (settings.AMO_SUBJECT_ENGLISH, "english"),
            (settings.AMO_SUBJECT_HISTORY, "history"),
            (settings.AMO_SUBJECT_RUSSIAN, "russian"),
            (settings.AMO_SUBJECT_PHYSICS, "physics"),
            (settings.AMO_SUBJECT_CHEMISTRY, "chemistry"),
            (settings.AMO_SUBJECT_LITERATURE, "literature"),
            (settings.AMO_SUBJECT_MATH_PROF_MASHA, "maths"),
            (settings.AMO_SUBJECT_MATH_PROF_SASHA, "maths2"),
            (settings.AMO_SUBJECT_MATH_PROF_ILYAS, "maths3"),
            (settings.AMO_SUBJECT_MATH_BASE, "maths-base"),
            (settings.AMO_SUBJECT_BIOLOGY_ZHENYA, "biology"),
            (settings.AMO_SUBJECT_BIOLOGY_GELYA, "biology2"),
            (settings.AMO_SUBJECT_BIOLOGY_GLEB, "biology3"),
            (settings.AMO_SUBJECT_INFORMATICS, "informatics"),
            (settings.AMO_SUBJECT_GEOGRAPHY, "geography"),
            (settings.AMO_SUBJECT_MATH_OGE, "maths-oge"),
            (settings.AMO_SUBJECT_GEOGRAPHY_OGE, "geography-oge"),
        ],
    )
    def test_map_ege_and_oge(self, enum_id: int, designation: str) -> None:
        """Предметы ЕГЭ и ОГЭ превращаются в код платформы."""
        assert map_subject_to_designation(enum_id) == designation

    @pytest.mark.parametrize(
        ("enum_id", "designation"),
        [
            (settings.AMO_SUBJECT_MATH_7_8, "middle_math"),  # Математика 6 класс
            (settings.AMO_SUBJECT_MATH_7, "middle_math"),
            (settings.AMO_SUBJECT_MATH_8, "middle_math"),
            (settings.AMO_SUBJECT_RUSSIAN_MIDDLE, "russian-middle"),  # Русский 7 класс
            (settings.AMO_SUBJECT_RUSSIAN_8, "russian-middle"),
            (settings.AMO_SUBJECT_PHYSICS_MIDDLE, "middle_physic"),  # Физика 8 класс
            (settings.AMO_SUBJECT_HISTORY_MIDDLE, "history-middle"),  # История 7 класс
            (settings.AMO_SUBJECT_HISTORY_8, "history-middle"),
        ],
    )
    def test_map_middle_school(self, enum_id: int, designation: str) -> None:
        """Все значения средней школы по классам превращаются в код предмета."""
        assert map_subject_to_designation(enum_id) == designation

    def test_literature_oge_has_no_designation(self) -> None:
        """Для 'Литература | ОГЭ' кода платформы нет, ошибка понятная."""
        with pytest.raises(ValueError, match="не задан код платформы"):
            map_subject_to_designation(LITERATURE_OGE_ENUM_ID)

    def test_map_unknown_subject_raises_error(self) -> None:
        """Неизвестный ID предмета вызывает ошибку."""
        with pytest.raises(ValueError, match="не задан код платформы"):
            map_subject_to_designation(999999)


class TestGetClassMapping:
    """Тесты для функции get_class_mapping."""

    def test_mapping_contains_all_classes(self) -> None:
        """Маппинг содержит все 11 вариантов классов."""
        assert len(get_class_mapping()) == 11

    def test_mapping_values_are_integers(self) -> None:
        """Значения маппинга - номера классов."""
        for value in get_class_mapping().values():
            assert isinstance(value, int)
            assert 1 <= value <= 11


class TestMapClassToNumber:
    """Тесты для функции map_class_to_number."""

    @pytest.mark.parametrize(
        ("enum_id", "number"),
        [
            (settings.AMO_CLASS_5_6, 6),
            (settings.AMO_CLASS_7, 7),
            (settings.AMO_CLASS_8, 8),
            (settings.AMO_CLASS_9, 9),
            (settings.AMO_CLASS_10, 10),
            (settings.AMO_CLASS_11, 11),
            (settings.AMO_CLASS_YOUNGER_9, 8),
            (settings.AMO_CLASS_UNIVERSITY, 11),
            (settings.AMO_CLASS_NOT_STUDENT, 11),
        ],
    )
    def test_map_class(self, enum_id: int, number: int) -> None:
        """enum_id класса превращается в номер класса."""
        assert map_class_to_number(enum_id) == number

    def test_map_class_from_text(self) -> None:
        """Класс, записанный текстом, преобразуется в число."""
        assert map_class_to_number("8") == 8

    def test_map_unknown_class_raises_error(self) -> None:
        """Неизвестный ID класса вызывает ошибку."""
        with pytest.raises(ValueError, match="Маппинг для класса"):
            map_class_to_number(999999)


class TestMiddleSchoolTariffNames:
    """Тесты для функции get_middle_school_tariff_names."""

    def test_tariffs(self) -> None:
        """Для средней школы поддерживаются тарифы Базовый и Контроль+."""
        assert get_middle_school_tariff_names() == {
            settings.AMO_COURSE_BAZOVYY: "Базовый",
            settings.AMO_COURSE_KONTROL_PLUS: "Контроль+",
        }


class TestMiddleSchoolSubjects:
    """Тесты для функции get_middle_school_subjects."""

    def test_subjects(self) -> None:
        """Предметы средней школы: слово из названия курса платформы и класс предмета."""
        assert get_middle_school_subjects() == {
            settings.AMO_SUBJECT_MATH_7_8: ("Математика", 6),
            settings.AMO_SUBJECT_MATH_7: ("Математика", 7),
            settings.AMO_SUBJECT_MATH_8: ("Математика", 8),
            settings.AMO_SUBJECT_RUSSIAN_MIDDLE: ("Русский язык", 7),
            settings.AMO_SUBJECT_RUSSIAN_8: ("Русский язык", 8),
            settings.AMO_SUBJECT_PHYSICS_MIDDLE: ("Физика", 8),
            settings.AMO_SUBJECT_HISTORY_MIDDLE: ("История", 7),
            settings.AMO_SUBJECT_HISTORY_8: ("История", 8),
        }
