import pytest
from main import BooksCollector



class TestBooksCollector:

    #Проверка валидных и невалидных имен книг
    @pytest.mark.parametrize("book_name, expected_result",[
        ('Валидное имя книги', True), #валидное Имя кгиги 
        ("А"*40, True),               #40 символов для имени
        ("Б"*41, False),              #41 символ для имени 
        ("", False)                   #Пустое имя
        
    ])
    def test_add_new_book_positive_and_negative_tests(self,book_name,expected_result):
        
        self.collector = BooksCollector()

        self.collector.add_new_book(book_name)
     

        assert (book_name in self.collector.get_books_genre()) == expected_result

    #Добавление одной книги в словарь self.books_genere
    def test_add_new_book_add_one_books(self):

        self.collector = BooksCollector()

        self.collector.add_new_book("Война и мир")


        assert "Война и мир" in self.collector.get_books_genre()

    #Добавление жанра книге
    def test_set_book_genre_valid(self):
        
        self.collector = BooksCollector()

        self.collector.add_new_book('Дюна')
        self.collector.set_book_genre('Дюна', 'Фантастика')

        assert self.collector.get_books_genre() == {'Дюна':'Фантастика'} 

    #Получение жанра книги по ее имени
    def test_get_book_genre_true(self):

        self.collector = BooksCollector()

        self.collector.add_new_book("Дракула")  

        self.collector.set_book_genre("Дракула", "Ужасы")

        assert self.collector.get_book_genre("Дракула") == "Ужасы"       

    #Получаем количество книг по параметру жанра 
    @pytest.mark.parametrize("book_name",[
        ["Горе от ума","Дюна"]
    ])
    def test_get_books_with_specific_genre_count_book(self,book_name):
        
        self.collector = BooksCollector()

        for name in book_name:
            self.collector.add_new_book(name)  
         

        self.collector.set_book_genre(book_name[0],"Комедии")  
        self.collector.set_book_genre(book_name[1],"Фантастика")


        assert len(self.collector.get_books_with_specific_genre("Фантастика")) == 1

    #получаем словарь self.books_genere
    @pytest.mark.parametrize("books_name",[
        ['Дюна','Дракула','Горе от ума']
    ])
    def test_get_books_genre_return_dict_content(self,books_name):
        
        self.collector = BooksCollector()

        for name in books_name:
            self.collector.add_new_book(name)
        

        assert self.collector.get_books_genre() == {'Дюна':'', 
                                         'Дракула':'', 
                                         'Горе от ума':''
                                        }    
    #Подходящии книги детям
    @pytest.mark.parametrize("book_name",[
        ['Алиса в Стране Чудес','Дракула']
])        
    def test_get_books_for_children_add_list(self,book_name):

        self.collector = BooksCollector()

        for name in book_name:
            self.collector.add_new_book(name)
    

        self.collector.set_book_genre(book_name[0], 'Фантастика')
        self.collector.set_book_genre(book_name[1],'Ужасы')

        self.collector.get_books_for_children()
       

        assert self.collector.get_books_for_children() == ['Алиса в Стране Чудес']
    
    #Добавления книги в список self.favorites
    @pytest.mark.parametrize("book_name",[
        ['Алиса в Стране Чудес','Дюна','Горе от ума']
    ])
    
    def test_add_book_in_favorites_add_favorites_list(self,book_name):

        self.collector = BooksCollector()

        for name in book_name:
            self.collector.add_new_book(name)

        
        self.collector.add_book_in_favorites(book_name[0])
        self.collector.add_book_in_favorites(book_name[1])
        

        assert self.collector.get_list_of_favorites_books() == ['Алиса в Стране Чудес','Дюна']
    #Проверка удаления книги из листа self.favorites
    @pytest.mark.parametrize("books_name",[
        ['Алиса в Стране Чудес','Дюна','Горе от ума']
    ])
    def test_delete_book_from_favorites_delete_one_name_in_favorites_list(self,books_name):  

        self.collector = BooksCollector()

        for name in books_name:
            self.collector.add_new_book(name)
        
        self.collector.add_book_in_favorites(books_name[0])
        self.collector.add_book_in_favorites(books_name[1])
        self.collector.add_book_in_favorites(books_name[2])

        self.collector.delete_book_from_favorites(books_name[2])


        assert self.collector.get_list_of_favorites_books() == ['Алиса в Стране Чудес', 'Дюна']

    #Проверка получения коректного списка self.favorites
    @pytest.mark.parametrize("books_name",[
        ['Алиса в Стране Чудес','Дюна','Горе от ума']
    ])

    def test_get_list_of_favorites_books_return_current_favorites_list(self,books_name):
        
        self.collector = BooksCollector()

        for name in books_name:
            self.collector.add_new_book(name)
        
        self.collector.add_book_in_favorites(books_name[0])
        self.collector.add_book_in_favorites(books_name[1])
        self.collector.add_book_in_favorites(books_name[2])
        

        assert self.collector.get_list_of_favorites_books() == ['Алиса в Стране Чудес','Дюна','Горе от ума']    