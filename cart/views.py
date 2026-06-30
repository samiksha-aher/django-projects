from django.shortcuts import render, redirect, get_object_or_404
from .models import Book




def add_cart(request,id):

    cart = request.session.get("cart",{})


    if str(id) in cart:

        cart[str(id)] += 1


    else:

        cart[str(id)] = 1



    request.session["cart"] = cart


    return redirect("cart")







def cart(request):


    cart = request.session.get("cart",{})


    books = []


    total = 0



    for id,qty in cart.items():


        book = get_object_or_404(
            Book,
            id=id
        )


        subtotal = book.price * qty


        total += subtotal



        books.append(
            {
                "book":book,
                "qty":qty,
                "subtotal":subtotal
            }
        )





    shipping = 40 if total else 0



    return render(
        request,
        "cart.html",
        {
            "items":books,
            "total":total,
            "shipping":shipping,
            "grand":total+shipping
        }
    )









def remove_cart(request,id):


    cart=request.session.get(
        "cart",
        {}
    )



    if str(id) in cart:


        del cart[str(id)]



    request.session["cart"]=cart


    return redirect("cart")









def update_cart(request,id):


    cart=request.session.get(
        "cart",
        {}
    )



    qty=int(
        request.POST.get("qty")
    )


    cart[str(id)] = qty



    request.session["cart"]=cart



    return redirect("cart")

def buy_now(request, id):

    book = Book.objects.get(id=id)

    cart = request.session.get("cart", {})

    cart[str(book.id)] = 1

    request.session["cart"] = cart

    return redirect("checkout")

