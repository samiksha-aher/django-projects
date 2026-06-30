from django.shortcuts import render, redirect
from .models import Order, OrderItem
from store.models import Book
import random

from django.contrib.auth.decorators import login_required


@login_required(login_url='login')
def checkout(request):

    cart = request.session.get("cart", {})


    books = []
    total = 0


    for id, qty in cart.items():

        book = Book.objects.get(id=id)

        subtotal = book.price * qty

        total += subtotal


        books.append({
            "book": book,
            "qty": qty,
            "subtotal": subtotal
        })


    shipping = 40 if total else 0

    final_total = total + shipping



    if request.method == "POST":


        order_id = "TRR" + str(
            random.randint(10000,99999)
        )


        order = Order.objects.create(

            order_id=order_id,

            full_name=request.POST.get(
                "full_name"
            ),

            email=request.POST.get(
                "email"
            ),

            phone=request.POST.get(
                "phone"
            ),

            address=request.POST.get(
                "address"
            ),

            total_amount=final_total
        )



        for item in books:

            OrderItem.objects.create(

                order=order,

                book=item["book"],

                quantity=item["qty"],

                price=item["book"].price
            )



        # clear cart
        request.session["cart"] = {}


        # save order id
        request.session["order_id"] = order.order_id


        return redirect(
            "success"
        )




    return render(
        request,
        "checkout.html",
        {
            "items":books,
            "subtotal":total,
            "shipping":shipping,
            "total":final_total
        }
    )


def success(request):

    order_id = request.session.get("order_id")

    order = Order.objects.get(
        order_id=order_id
    )

    return render(
        request,
        "success.html",
        {
            "order": order,
            "order_id": order.order_id
        }
    )

   

def my_orders(request):

    orders = Order.objects.all().order_by("-created_at")

    return render(
        request,
        "my_orders.html",
        {
            "orders": orders
        }
    )