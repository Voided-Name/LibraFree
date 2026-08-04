from django.http import Http404, HttpResponse, HttpRequest
from django.shortcuts import get_object_or_404, render

from .models import Author, Book

# Create your views here.


def index(request: HttpRequest) -> HttpResponse:
    latest_books_added = Book.objects.order_by("-date_added")[:5]
    context = {"latest_books_added": latest_books_added}
    return render(request, "library/index.html", context)


def books(request: HttpRequest) -> HttpResponse:
    books = Book.objects.order_by("title")
    return render(request, "library/books.html", {"books": books})


def add_book(request: HttpRequest) -> HttpResponse:
    books = Book.objects.order_by("title")
    return render(request, "library/books.html", {"books": books})


def add_books(request: HttpRequest) -> HttpResponse:
    authors = Author.objects.all()
    return render(request, "library/add_books.html", {"authors": authors})


def book_detail(request: HttpRequest, book_id) -> HttpResponse:
    book = get_object_or_404(Book, pk=book_id)
    return render(request, "library/book_detail.html", {"book": book})


def authors(request):
    authors = Author.objects.all()
    return render(request, "library/authors.html", {"authors": authors})


def author_detail(request, author_id):
    try:
        author = Author.objects.get(pk=author_id)
    except Book.DoesNotExist:
        raise Http404("Author does not exist")
    books = Book.objects.filter(author=author)
    return render(
        request, "library/author_detail.html", {"author": author, "books": books}
    )
