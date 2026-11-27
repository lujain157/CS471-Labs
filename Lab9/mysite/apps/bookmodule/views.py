from django.http import HttpResponse
from django.shortcuts import render
from .models import Book, Student, Address, Publisher, Author
from django.db.models import Q, Count, Sum, Avg, Max, Min
from django.db.models import F, FloatField, ExpressionWrapper


def index(request):
    return render(request, "bookmodule/index.html")


def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def html5_links(request):
    return render(request, 'bookmodule/html5/links.html')


def html5_formatting(request):
    return render(request, 'bookmodule/html5/formatting.html')


def html5_listing(request):
    return render(request, 'bookmodule/html5/listing.html')


def html5_tables(request):
    return render(request, 'bookmodule/html5/tables.html')


# =====================================
# Task 1: Display HTML Search Form
# =====================================

# def search(request):
#     return render(request, 'bookmodule/search.html')


# =====================================
# Task 2: Handle HTML Form Submission
# =====================================

def search(request):
    if request.method == "POST":
        string = (request.POST.get('keyword') or '').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')


def __getBooksList():
    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley'
    }

    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }

    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov'
    }

    return [book1, book2, book3]


# =====================================
# Lab 7 - Task 3: Simple Queries
# =====================================

def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


# =====================================
# Lab 7 - Task 4: Complex Queries
# =====================================

def complex_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]

    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')


# =====================================
# Lab 8
# =====================================

# Task 1
def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': books})


# Task 2
def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})


# Task 3
def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) &
        (~Q(title__icontains='qu') | ~Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})


# Task 4
def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': books})


# Task 5
def lab8_task5(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/lab8_task5.html', {'stats': stats})


# Task 7
def lab8_task7(request):
    cities = Student.objects.values('address__city').annotate(
        total_students=Count('id')
    )
    return render(request, 'bookmodule/lab8_task7.html', {'cities': cities})


# =====================================
# Lab 9
# =====================================

# Task 1
def lab9_task1(request):
    total = Book.objects.aggregate(total=Sum('quantity'))['total'] or 1

    books = Book.objects.annotate(
        availability=ExpressionWrapper(
            F('quantity') * 100.0 / total,
            output_field=FloatField()
        )
    )

    return render(request, 'bookmodule/lab9_task1.html', {'books': books})


# Task 2
def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )

    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


# Task 3
def lab9_task3(request):
    publishers = Publisher.objects.annotate(
        oldest_book=Min('book__pubdate')
    )

    for publisher in publishers:
        publisher.oldest_title = Book.objects.filter(
            publisher=publisher
        ).order_by('pubdate', 'id').first()

    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})


# Task 4
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )

    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})


# Task 5
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        highly_rated=Count(
            'book', filter=Q(book__rating__gte=4)
        )
    )

    for publisher in publishers:
        publisher.rated_books = Book.objects.filter(
            publisher=publisher, rating__gte=4
        )

    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})


# Task 6
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        book_count=Count(
            'book',
            filter=Q(
                book__price__gt=50,
                book__quantity__lt=5,
                book__quantity__gte=1
            )
        )
    )

    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})