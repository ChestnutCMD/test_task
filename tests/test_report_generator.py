import pytest
import os
import sys
from report_generator import ReportGenerator

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


def test_generate_average_rating_report():
    """Тест генерации отчета среднего рейтинга"""
    generator = ReportGenerator()

    test_data = [
        {'brand': 'apple', 'rating': '4.9'},
        {'brand': 'samsung', 'rating': '4.8'},
        {'brand': 'apple', 'rating': '4.7'},
        {'brand': 'xiaomi', 'rating': '4.6'},
    ]

    result = generator.generate_report('average-rating', test_data)

    assert len(result) == 3
    assert result[0]['brand'] == 'apple'
    assert result[0]['rating'] == 4.8
    assert result[1]['brand'] == 'samsung'
    assert result[1]['rating'] == 4.8
    assert result[2]['brand'] == 'xiaomi'
    assert result[2]['rating'] == 4.6


def test_generate_average_rating_report_empty_data():
    """Тест с пустыми данными"""
    generator = ReportGenerator()
    result = generator.generate_report('average-rating', [])
    assert result == []


def test_generate_average_rating_report_invalid_ratings():
    """Тест с некорректными рейтингами"""
    generator = ReportGenerator()

    test_data = [
        {'brand': 'apple', 'rating': '4.9'},
        {'brand': 'samsung', 'rating': 'invalid'},
        {'brand': 'apple', 'rating': '4.7'},
        {'brand': 'nobrand'},  # нет рейтинга
        {'brand': 'empty_rating', 'rating': ''},
    ]

    result = generator.generate_report('average-rating', test_data)

    assert len(result) == 1  # только apple с валидными рейтингами
    assert result[0]['brand'] == 'apple'
    assert result[0]['rating'] == 4.8


def test_unknown_report_type():
    """Тест неизвестного типа отчета"""
    generator = ReportGenerator()

    with pytest.raises(ValueError) as exc_info:
        generator.generate_report('unknown-report', [])

    assert 'Unknown report type' in str(exc_info.value)


def test_register_new_report():
    """Тест регистрации нового отчета"""
    generator = ReportGenerator()

    def custom_report_handler(data):
        return [{'custom': 'data'}]

    generator.register_report('custom-report', custom_report_handler)

    result = generator.generate_report('custom-report', [])
    assert result == [{'custom': 'data'}]


def test_get_available_reports():
    """Тест получения списка доступных отчетов"""
    generator = ReportGenerator()
    available_reports = generator.get_available_reports()

    assert 'average-rating' in available_reports
    assert isinstance(available_reports, list)
