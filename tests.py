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


    #тестируем функцию __init__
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
        assert collector.get_book_genre(name) == ''

    # тестируем функцию get_book_genre
    # проверим, что про валидном значении функция выдает верный результат
    def test_get_book_genre_valid_genre_returns_genre(self, collector):
        name = '1+1'
        collector.add_new_book(name)
        collector.set_book_genre(name, 'Комедии') 
        assert collector.get_book_genre(name) == 'Комедии'

    # тестируем функцию test_get_books_with_specific_genre
    # проверим, что функция действительно выдает только нужные жанры
    def test_get_books_with_specific_genre_fantasy_shows_only_matching(self, collector):
        # добавляем книги в словарь и устанавливаем им жанр
        for name, genre in [
            ['Дюна', 'Фантастика'],
            ['Интерстеллар', 'Фантастика'],
            ['Матрица', 'Фантастика'],
            ['Оно', 'Ужасы'],
            ['Аватар', 'Фантастика'],
            ['1+1', 'Комедии']
        ]:
            collector.add_new_book(name)
            collector.set_book_genre(name, genre)
        assert collector.get_books_with_specific_genre('Фантастика') == ['Дюна', 'Интерстеллар', 'Матрица', 'Аватар']

        

