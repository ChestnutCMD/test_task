import csv
import os
from typing import List, Dict, Any


def read_csv_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    """
    Читает данные из нескольких CSV файлов и возвращает объединенный список
    """
    all_data = []

    for file_path in file_paths:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            try:
                for row in reader:
                    all_data.append(row)
            except csv.Error as e:
                raise ValueError(f"Error reading CSV file {file_path}: {e}")

    return all_data
