from main import BooksCollector
import pytest


class TestBooksCollector:


    @pytest.mark.parametrize("book_name, expected_result",[
        ('Valid book name', True),
        ("F"*39, True),
        ("B"*41, False),
        ("", False)
        
    ])
    def test_add_new_book_positive_and_negative_tests(collector,book_name,expected_result):
        
        for name in book_name:
            result = collector.add_new_book(name)
            
            assert result == expected_result
            assert (name in collector.books_gener) == expected_result
            

    def test_add_new_book_add_one_books(self,collector):

        self.book_name = 'Война и мир'
        collector.add_new_book(self.book_name)


        assert self.book_name in collector.books_genre

    def test_set_book_genre_valid(self,collector):
        
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')

        assert collector.books_genre['Дюна'] == 'Фантастика'

    def test_get_book_genre_true(self,collector):

        collector.add_new_book('Дракула')  
        collector.set_book_genre('Дракула', 'Ужасы')

        assert collector.books_genre.get('Дракула') == 'Ужасы'

    def test_get_books_with_specific_genre_count_book(self,collector):

        collector.add_new_book('Горе от ума')  
        collector.add_new_book('Дюна') 

        collector.set_book_genre('Горе от ума','Комедии')  
        collector.set_book_genre('Дюна','Фантастика')


        assert len(collector.get_books_with_specific_genre('Фантастика')) == 1
   
    @pytest.mark.parametrize("books_name",[
        ['Дюна','Дракула','Горе от ума']
    ])
    def test_get_books_genre_return_dict_content(self,collector,books_name):

        for name in books_name:
            collector.add_new_book(name)
        

        assert collector.books_genre == {'Дюна':'', 
                                         'Дракула':'', 
                                         'Горе от ума':''
                                        }
        
    def test_get_books_for_children_add_list(self,collector):

        collector.add_new_book('Алиса в Стране Чудес')
        collector.add_new_book('Дракула')

        collector.set_book_genre('Алиса в Стране Чудес', 'Фантастика')
        collector.set_book_genre('Дракула','Ужасы')

        collector.get_books_for_children()
       

        assert collector.get_books_for_children() == ['Алиса в Стране Чудес']
    
    @pytest.mark.parametrize("books_name",[
        ['Алиса в Стране Чудес','Дюна','Горе от ума']
    ])
   
    def test_add_book_in_favorites_add_favorites_list(self,collector,books_name):

        for name in books_name:
            collector.add_new_book(name)

        for name in books_name:
            collector.add_book_in_favorites(books_name[0])
            collector.add_book_in_favorites(books_name[1])
        

        assert collector.favorites == ['Алиса в Стране Чудес','Дюна']

    @pytest.mark.parametrize("books_name",[
        ['Алиса в Стране Чудес','Дюна','Горе от ума']
    ])
    def test_delete_book_from_favorites_delete_one_name_in_favorites_list(self,collector,books_name):  

        for name in books_name:
            collector.add_new_book(name)
        
        for name in books_name:
            collector.add_book_in_favorites(name)

            collector.delete_book_from_favorites('Горе от ума')


        assert collector.favorites == ['Алиса в Стране Чудес', 'Дюна']
    
    @pytest.mark.parametrize("books_name",[
        ['Алиса в Стране Чудес',
        'Дюна',
        'Горе от ума']
    ])
    def test_get_list_of_favorites_books_return_current_favorites_list(self,collector,books_name):
        
        for name in books_name:
            collector.add_new_book(name)
        
        for name in books_name:
            collector.add_book_in_favorites(name)
        

        assert collector.get_list_of_favorites_books() == ['Алиса в Стране Чудес','Дюна','Горе от ума']