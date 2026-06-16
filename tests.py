import pytest

from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self, collector):
        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_genre, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()


    # тестируем функцию __init__
    # используем фикстуру collector, которая создает новый объект
    def test_favorites_is_list(self, collector):
        # проверяем что favorites ялвяется списком
        assert type(collector.favorites) == list

    # тестируем функцию add_new_book
    # проверим, что книге возможно присвоить название из 1, 2, 39 и 40 символов
    @pytest.mark.parametrize('name', ['Z', 'H.', 'Записки о Шерлоке Холмсе (сборник глав)', 'Удивительные приключения Робинзона Крузо'])
    def test_add_new_book_valid_length_success_add(self, collector, name):
        collector.add_new_book(name)
        assert name in collector.books_genre

    # тестируем функцию set_book_genre
    # проверим, что книги нельзя присвоить жанр, которого нет в списке genre
    def test_set_book_genre_not_in_list_genre_not_add(self, collector):
        # добавляем книгу в список books_genre
        name = '1+1'
        collector.add_new_book(name)
        # устанавливаем жанр книги, которого НЕТ в genre
        collector.set_book_genre(name, 'Драма') 
        # проверяем, что жанр не установился
        assert collector.books_genre[name] == ''

    # тестируем функцию get_book_genre
    # проверим, что про валидном значении функция выдает верный результат
    def test_get_book_genre_valid_genre_returns_genre(self, collector):
        name = '1+1'
        collector.add_new_book(name)
        collector.set_book_genre(name, 'Комедии') 
        assert collector.get_book_genre(name) == 'Комедии'

    # тестируем функцию test_get_books_with_specific_genre
    # проверим, что функция действительно выдает только нужные жанры
    # используем фикстуру filled_collector, где уже есть фильмы с разными жанрами
    def test_get_books_with_specific_genre_fantasy_shows_only_matching(self, filled_collector):
        assert filled_collector.get_books_with_specific_genre('Фантастика') == ['Дюна', 'Интерстеллар', 'Матрица', 'Аватар']

    # тестируем функцию get_books_genre
    def test_get_books_genre_valid_collection_return_dict(self, filled_collector):
        # проверим, что словарь, который выдает функция соответсвует внутреннему словарю класса
        assert filled_collector.get_books_genre() == filled_collector.books_genre

    # тестируем функцию get_books_for_children
    def test_get_books_for_children_valid_collection_return_allowed_books(self, filled_collector):
        # проверим что функция вернула книги без жанра "ужасы"
        assert filled_collector.get_books_for_children() == ['Дюна', 'Интерстеллар', 'Матрица', 'Аватар', '1+1']

    # тестируем функцию add_book_in_favorites
    def test_add_book_in_favorites_book_not_add_twice(self, collector_with_favorites):
        # пытаемся добавить фильм 'Оно' повторно
        collector_with_favorites.add_book_in_favorites('Оно')
        assert collector_with_favorites.favorites == ['Дюна', 'Оно', 'Аватар']

    # тестируем функцию delete_book_from_favorites
    def test_delete_book_from_favorites_book_removes(self, collector_with_favorites):
        name = 'Оно'
        collector_with_favorites.delete_book_from_favorites(name)
        # проверяем, что книга удалилась из избранного 
        assert collector_with_favorites.favorites == ['Дюна', 'Аватар']

    # тестируем функцию get_list_of_favorites_books
    def test_get_list_of_favorites_books_valid_collection_return_list(self, collector_with_favorites):
        # проверим, что список который вернула функция, соответствует списку класса
        assert collector_with_favorites.get_list_of_favorites_books() == collector_with_favorites.favorites
