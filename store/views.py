from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.db.models import Q
from django.http import JsonResponse
from datetime import timedelta

from .models import Book




# HOME PAGE

def home(request):

    new_books = Book.objects.filter(

        created_at__gte =
        timezone.now() - timedelta(hours=24)

    ).order_by("-created_at")



    return render(
        request,
        "home.html",
        {
            "new_books": new_books
        }
    )







# BOOKS PAGE WITH FILTERS

def books(request):

    books = Book.objects.all()



    # CATEGORY FILTER

    category = request.GET.get("category")


    if category:

        books = books.filter(
            category=category
        )





    # PRICE FILTER

    price = request.GET.get("price")


    if price:

        books = books.filter(
            price__lte=price
        )





    # SORTING

    sort = request.GET.get("sort")



    if sort == "low":

        books = books.order_by(
            "price"
        )



    elif sort == "high":

        books = books.order_by(
            "-price"
        )



    elif sort == "new":

        books = books.order_by(
            "-created_at"
        )



    elif sort == "old":

        books = books.order_by(
            "created_at"
        )



    elif sort == "name":

        books = books.order_by(
            "title"
        )







    categories = Book.objects.values_list(
        "category",
        flat=True
    ).distinct()



    return render(
        request,
        "books.html",
        {
            "books": books,
            "categories": categories
        }
    )








# NEW ARRIVALS PAGE

def new_arrivals(request):

    books = Book.objects.filter(

        created_at__gte =
        timezone.now() - timedelta(hours=24)

    ).order_by("-created_at")



    return render(
        request,
        "new_arrivals.html",
        {
            "books": books
        }
    )








# BOOK DETAIL

def detail(request, id):

    book = get_object_or_404(
        Book,
        id=id
    )


    return render(
        request,
        "detail.html",
        {
            "book": book
        }
    )










# SEARCH PAGE

def search_books(request):

    query = request.GET.get("q")


    books = Book.objects.none()



    if query:


        books = Book.objects.filter(


            Q(title__icontains=query)

            |

            Q(author__icontains=query)

            |

            Q(category__icontains=query)

        )



    return render(
        request,
        "search.html",
        {
            "books": books,
            "query": query
        }
    )










# LIVE SEARCH SUGGESTIONS

def search_suggestions(request):

    query = request.GET.get(
        "q",
        ""
    )


    results = []



    if query:


        books = Book.objects.filter(


            Q(title__icontains=query)

            |

            Q(author__icontains=query)

            |

            Q(category__icontains=query)

        )[:8]




        for book in books:


            results.append({

                "id": book.id,

                "title": book.title,

                "author": book.author,

                "category": book.category

            })




    return JsonResponse(
        {
            "results": results
        }
    )


def best_sellers(request):

    books = Book.objects.filter(
        is_bestseller=True
    )

    print("BEST SELLER COUNT:", books.count())

    return render(
        request,
        "best-sellers.html",
        {
            "books":books
        }
    )


def offers(request):

    return render(
        request,
        "offers.html"
    )