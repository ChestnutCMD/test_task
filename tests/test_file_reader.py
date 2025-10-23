import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from file_reader import read_csv_files


def test_read_csv_files_single_file(csv_file_1):
    data = read_csv_files([csv_file_1])

    assert len(data) == 3
    assert data[0]['name'] == 'iphone 15 pro'
    assert data[0]['brand'] == 'apple'
    assert data[0]['rating'] == '4.9'


def test_read_csv_files_multiple_files(csv_file_1, csv_file_2):
    data = read_csv_files([csv_file_1, csv_file_2])

    assert len(data) == 6
    brands = [item['brand'] for item in data]
    assert brands.count('apple') == 2
    assert brands.count('samsung') == 2
    assert brands.count('xiaomi') == 2


def test_read_csv_files_file_not_found():
    with pytest.raises(FileNotFoundError):
        read_csv_files(['nonexistent_file.csv'])


def test_read_csv_files_empty():
    data = read_csv_files([])
    assert data == []
