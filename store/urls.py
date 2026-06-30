from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),


    path(
        "books/",
        views.books,
        name="books"
    ),


    path(
        "new-arrivals/",
        views.new_arrivals,
        name="new_arrivals"
    ),


    path(
        "search/",
        views.search_books,
        name="search"
    ),


    path(
        "search-suggestions/",
        views.search_suggestions,
        name="search_suggestions"
    ),



    path(
        "detail/<int:id>/",
        views.detail,
        name="detail"
    ),

    path(
    'best-sellers/',
    views.best_sellers,
    name='best_sellers'
   ),

   path(
    'offers/',
    views.offers,
    name='offers'
   )

]