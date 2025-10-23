from collections import defaultdict
from typing import List, Dict, Any, Callable


class ReportGenerator:
    """
    Генератор отчетов на основе данных о продуктах
    """

    def __init__(self) -> None:
        self._report_handlers: Dict[str, Callable] = {
            'average-rating': self._generate_average_rating_report,
        }

    def generate_report(self, report_type: str, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчет указанного типа на основе переданных данных
        """
        if report_type not in self._report_handlers:
            available_reports = list(self._report_handlers.keys())
            raise ValueError(
                f"Unknown report type: '{report_type}'. "
                f"Available reports: {available_reports}"
            )

        handler = self._report_handlers[report_type]
        return handler(data)

    def register_report(self, report_type: str, handler: Callable) -> None:
        """
        Регистрирует новый тип отчета
        """
        self._report_handlers[report_type] = handler

    def get_available_reports(self) -> List[str]:
        """
        Возвращает список доступных отчетов
        """
        return list(self._report_handlers.keys())

    def _generate_average_rating_report(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчет со средним рейтингом по брендам
        """
        brand_ratings = defaultdict(list)

        for item in data:
            brand = item.get('brand')
            rating_str = item.get('rating', '')

            if not brand or not rating_str:
                continue

            try:
                rating = float(rating_str)
                brand_ratings[brand].append(rating)
            except (ValueError, TypeError):
                continue

        if not brand_ratings:
            return []

        report_data = []
        for brand, ratings in brand_ratings.items():
            avg_rating = sum(ratings) / len(ratings)
            report_data.append({
                'brand': brand,
                'rating': round(avg_rating, 2)
            })

        report_data.sort(key=lambda x: x['rating'], reverse=True)

        for i, item in enumerate(report_data, 1):
            item['#'] = i

        return report_data
