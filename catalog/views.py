from django.shortcuts import render
from .models import Book, Author, BookInstance, Genre

# Create your views here.
def index(request):
    book_count = Book.objects.all().count()
    book_inst_count = BookInstance.objects.all().count()

    authors_count = Author.objects.all().count()

    available_instance = BookInstance.objects.filter(status__exact = BookInstance.LoanStatus.AVAILABLE).count()

    genre_count = Genre.objects.filter(name__icontains="fi").count()

    common_word_in_book = Book.objects.filter(title__icontains="habit").count()

    context = {
        'num_books' : book_count,
        'num_authors' : authors_count,
        'num_instances_available' : available_instance,
        'num_instances' : book_inst_count,
        'common_word_in_genre' : genre_count,
        'common_word_in_book' : common_word_in_book
    }

    return render(request, 'catalog/index.html', context)