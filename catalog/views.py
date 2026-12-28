from django.shortcuts import get_object_or_404
from django.shortcuts import render
from .models import Book, Author, BookInstance, Genre
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

# Create your views here.
def index(request):
    book_count = Book.objects.all().count()
    book_inst_count = BookInstance.objects.all().count()

    authors_count = Author.objects.all().count()

    available_instance = BookInstance.objects.filter(status__exact = BookInstance.LoanStatus.AVAILABLE).count()

    genre_count = Genre.objects.filter(name__icontains="fi").count()

    common_word_in_book = Book.objects.filter(title__icontains="habit").count()

    num_visits = request.session.get("num_visits", 0)

    num_visits += 1

    request.session["num_visits"] = num_visits

    context = {
        'num_books' : book_count,
        'num_authors' : authors_count,
        'num_instances_available' : available_instance,
        'num_instances' : book_inst_count,
        'common_word_in_genre' : genre_count,
        'common_word_in_book' : common_word_in_book,
        'num_visits' : num_visits
    }

    return render(request, 'catalog/index.html', context)

class BookListView(generic.ListView):
    model = Book
    paginate_by = 1
    context_object_name = 'book_list'   # your own name for the list as a template variable
    def get_queryset(self):
        return Book.objects.filter(title__icontains='who')[:5] # Get 5 books containing the title war
    template_name = 'catalog/book_list.html'  # Specify your own template name/location

class BookDetailView(generic.DetailView):
    model = Book

    def book_detail_view(request, primary_key):
        book = get_object_or_404(Book, pk=primary_key)
        return render(request, 'catalog/book_detail.html', context={'book': book})

class AuthorListView(generic.ListView):
    model = Author

class AuthorDetailView(generic.DetailView):
    model = Author

class LoanedBooksByUserListView(LoginRequiredMixin,generic.ListView):
    """Generic class-based view listing books on loan to current user."""
    model = BookInstance
    template_name = 'catalog/bookinstance_list_borrowed_user.html'
    paginate_by = 10

    def get_queryset(self):
        return (
            BookInstance.objects.filter(borrower=self.request.user)
            .filter(status__exact=BookInstance.LoanStatus.ON_LOAN)
            .order_by('due_back')
        )


class LoanedBooksAllListView(PermissionRequiredMixin, generic.ListView):
    """Generic class-based view listing all books on loan. Only visible to users with can_mark_returned permission."""
    model = BookInstance
    permission_required = 'catalog.can_mark_returned'
    template_name = 'catalog/bookinstance_list_borrowed_all.html'
    paginate_by = 10

    def get_queryset(self):
        return (
            BookInstance.objects.filter(status__exact=BookInstance.LoanStatus.ON_LOAN)
            .order_by('due_back')
        )