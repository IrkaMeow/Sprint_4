import pytest

from main import BooksCollector

# создаем новый экземпляр для каждого теста
@pytest.fixture
def collector():
    return BooksCollector()

# создаем готовым словарь с фильмами и жанрами
@pytest.fixture
def filled_collector(collector):
    movies = [
            ['Дюна', 'Фантастика'],
            ['Интерстеллар', 'Фантастика'],
            ['Матрица', 'Фантастика'],
            ['Оно', 'Ужасы'],
            ['Аватар', 'Фантастика'],
            ['1+1', 'Комедии']
    ]
    for name, genre in movies:
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)
    return collector

# создаем список с избранными книгами
@pytest.fixture
def collector_with_favorites(filled_collector):
    filled_collector.add_book_in_favorites('Дюна')
    filled_collector.add_book_in_favorites('Оно')
    filled_collector.add_book_in_favorites('Аватар')
    return filled_collector
