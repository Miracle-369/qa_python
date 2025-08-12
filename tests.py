from main import BooksCollector


class TestBooksCollector:


    
    def test_init(self):

        self.collector = BooksCollector()


        assert isinstance(self.collector.books_genre, dict)
        assert isinstance(self.collector.favorites, list)
        assert len(self.collector.genre) == 5
        assert len(self.collector.genre_age_rating) == 2

    def test_add_new_book_add_one_book(self):

        collector = BooksCollector()

        book_name = 'Война и мир'

        collector.add_new_book(book_name)


        assert book_name in collector.books_genre

    def test_set_book_genre_valid(self):
        
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')

        assert collector.books_genre['Дюна'] == 'Фантастика'

    def test_get_book_genre_true(self):

        collector = BooksCollector()

        collector.add_new_book('Дракула')  
        collector.set_book_genre('Дракула', 'Ужасы')

        assert collector.books_genre.get('Дракула') == 'Ужасы'

    def test_get_books_with_specific_genre_count_book(self):

        collector = BooksCollector()

        collector.add_new_book('Горе от ума')  
        collector.add_new_book('Дюна') 

        collector.set_book_genre('Горе от ума','Комедии')  
        collector.set_book_genre('Дюна','Фантастика')


        assert len(collector.get_books_with_specific_genre('Фантастика')) == 1

    def test_get_books_genre_return_dict_content(self):

        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Дракула')
        collector.add_new_book('Горе от ума')


        assert collector.books_genre == {'Дюна':'', 
                                         'Дракула':'', 
                                         'Горе от ума':''
                                        }
        
    def test_get_books_for_children_add_list(self):

        collector = BooksCollector()

        collector.add_new_book('Алиса в Стране Чудес')
        collector.add_new_book('Дракула')

        collector.set_book_genre('Алиса в Стране Чудес', 'Фантастика')
        collector.set_book_genre('Дракула','Ужасы')

        collector.get_books_for_children()
       
        assert collector.get_books_for_children() == ['Алиса в Стране Чудес']

    def test_add_book_in_favorites_add_favorites_list(self):

        collector = BooksCollector()

        collector.add_new_book('Алиса в Стране Чудес')
        collector.add_new_book('Дюна')
        collector.add_new_book('Горе от ума')

        collector.add_book_in_favorites('Алиса в Стране Чудес')
        collector.add_book_in_favorites('Дюна')

        assert len(collector.favorites) == 2

    def test_delete_book_from_favorites_delete_one_name_in_favorites_list(self):  

        collector = BooksCollector()

        collector.add_new_book('Алиса в Стране Чудес')
        collector.add_new_book('Дюна')
        collector.add_new_book('Горе от ума')

        collector.add_book_in_favorites('Алиса в Стране Чудес')
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Горе от ума')

        collector.delete_book_from_favorites('Горе от ума')

        assert collector.favorites == ['Алиса в Стране Чудес', 'Дюна']

    def test_get_list_of_favorites_books_return_current_favorites_list(self):

        collector = BooksCollector()

        collector.add_new_book('Алиса в Стране Чудес')
        collector.add_new_book('Дюна')
        collector.add_new_book('Горе от ума')

        collector.add_book_in_favorites('Алиса в Стране Чудес')
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Горе от ума')


        assert collector.get_list_of_favorites_books() == ['Алиса в Стране Чудес','Дюна','Горе от ума']