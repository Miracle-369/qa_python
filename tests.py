from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_one_books(self):

        self.collector = BooksCollector()

        self.book_name = 'Война и мир'
        self.collector.add_new_book(self.book_name)


        assert self.book_name in self.collector.books_genre

    def test_set_book_genre_valid(self):
        
        self.collector = BooksCollector()

        self.collector.add_new_book('Дюна')
        self.collector.set_book_genre('Дюна', 'Фантастика')

        assert self.collector.books_genre['Дюна'] == 'Фантастика'

    def test_get_book_genre_true(self):

        self.collector = BooksCollector()

        self.collector.add_new_book('Дракула')  
        self.collector.set_book_genre('Дракула', 'Ужасы')

        assert self.collector.books_genre.get('Дракула') == 'Ужасы'

    def test_get_books_with_specific_genre_count_book(self):

        self.collector = BooksCollector()

        self.collector.add_new_book('Горе от ума')  
        self.collector.add_new_book('Дюна') 

        self.collector.set_book_genre('Горе от ума','Комедии')  
        self.collector.set_book_genre('Дюна','Фантастика')


        assert len(self.collector.get_books_with_specific_genre('Фантастика')) == 1

    def test_get_books_genre_return_dict_content(self):

        self.collector = BooksCollector()

        self.collector.add_new_book('Дюна')
        self.collector.add_new_book('Дракула')
        self.collector.add_new_book('Горе от ума')


        assert self.collector.books_genre == {'Дюна':'', 
                                         'Дракула':'', 
                                         'Горе от ума':''
                                        }
        
    def test_get_books_for_children_add_list(self):

        self.collector = BooksCollector()

        self.collector.add_new_book('Алиса в Стране Чудес')
        self.collector.add_new_book('Дракула')

        self.collector.set_book_genre('Алиса в Стране Чудес', 'Фантастика')
        self.collector.set_book_genre('Дракула','Ужасы')

        self.collector.get_books_for_children()
       
        assert self.collector.get_books_for_children() == ['Алиса в Стране Чудес']

    def test_add_book_in_favorites_add_favorites_list(self):

        self.collector = BooksCollector()

        self.collector.add_new_book('Алиса в Стране Чудес')
        self.collector.add_new_book('Дюна')
        self.collector.add_new_book('Горе от ума')

        self.collector.add_book_in_favorites('Алиса в Стране Чудес')
        self.collector.add_book_in_favorites('Дюна')

        assert len(self.collector.favorites) == 2

    def test_delete_book_from_favorites_delete_one_name_in_favorites_list(self):  

        self.collector = BooksCollector()

        self.collector.add_new_book('Алиса в Стране Чудес')
        self.collector.add_new_book('Дюна')
        self.collector.add_new_book('Горе от ума')

        self.collector.add_book_in_favorites('Алиса в Стране Чудес')
        self.collector.add_book_in_favorites('Дюна')
        self.collector.add_book_in_favorites('Горе от ума')

        self.collector.delete_book_from_favorites('Горе от ума')

        assert self.collector.favorites == ['Алиса в Стране Чудес', 'Дюна']

    def test_get_list_of_favorites_books_return_current_favorites_list(self):

        self.collector = BooksCollector()

        self.collector.add_new_book('Алиса в Стране Чудес')
        self.collector.add_new_book('Дюна')
        self.collector.add_new_book('Горе от ума')

        self.collector.add_book_in_favorites('Алиса в Стране Чудес')
        self.collector.add_book_in_favorites('Дюна')
        self.collector.add_book_in_favorites('Горе от ума')


        assert self.collector.get_list_of_favorites_books() == ['Алиса в Стране Чудес','Дюна','Горе от ума']