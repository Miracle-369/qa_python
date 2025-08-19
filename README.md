Автотесты для книги 
Были реализованы тесты :
1 test_add_new_book_add_one_book Добавление одной новой книги 
2 test_set_book_genre_valid Присваеванию жанра книге 
3 test_get_book_genre_true проверили что можно получть по имени жанр книги 
4 test_get_books_with_specific_genre_count_book Проверили количесто книг по Жанру
5 test_get_books_genre_return_dict_content Проверили что вернулся словарь 
6 test_get_books_for_children_add_list отображение книги подходящие детям 
7 test_add_book_in_favorites_add_favorites_list Количество добавленых книг в favorites list
8 test_delete_book_from_favorites_delete_one_name_in_favorites_list Удаление одной книги из favorites list
9 test_get_list_of_favorites_books_return_current_favorites_list вернулся коректный список favorites
Зфпустить тест функцией python -m pytest -v tests.py