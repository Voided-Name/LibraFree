from django.urls import path

from . import views

app_name = "library"
urlpatterns = [
    path("", views.index, name="index"),
    path("books", views.books, name="books"),
    path(route="add_books", view=views.add_books, name="add_books"),
    path("add_book", views.add_book, name="add_book"),
    path("authors", views.authors, name="authors"),
    path("book/<int:book_id>/", views.book_detail, name="book_detail"),
    path("author/<int:author_id>/", views.author_detail, name="author_detail"),
]
