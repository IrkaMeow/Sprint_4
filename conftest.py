import pytest

from main import BooksCollector

# создаем новый экземпляр для каждого теста
@pytest.fixture
def collector():
    return BooksCollector()
