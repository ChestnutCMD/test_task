import pytest
import tempfile
import os


@pytest.fixture
def sample_csv_data_1():
    return """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6"""


@pytest.fixture
def sample_csv_data_2():
    return """name,brand,price,rating
iphone 14,apple,899,4.7
galaxy s22,samsung,999,4.5
poco f4,xiaomi,299,4.4"""


@pytest.fixture
def csv_file_1(sample_csv_data_1):
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(sample_csv_data_1)
        temp_path = f.name

    yield temp_path
    os.unlink(temp_path)


@pytest.fixture
def csv_file_2(sample_csv_data_2):
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(sample_csv_data_2)
        temp_path = f.name

    yield temp_path
    os.unlink(temp_path)
