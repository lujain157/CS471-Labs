from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="books.index"),
    path('index2/<int:val1>/', views.index2),
    path('list_books/', views.list_books, name="books.list_books"),
    path('search', views.search, name='books.search'),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),
        path('html5/links', views.html5_links, name='html5_links'),
        path('html5/text/formatting', views.html5_formatting, name='html5_formatting'),
    path('html5/listing', views.html5_listing, name='html5_listing'),
    path('html5/tables', views.html5_tables, name='html5_tables'),
    path('simple/query', views.simple_query, name='simple_query'),
        path('complex/query', views.complex_query, name='complex_query'),
]