from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.cart,
        name="cart"
    ),


    path(
        "add-cart/<int:id>/",
        views.add_cart,
        name="add_cart"
    ),


    path(
        "remove-cart/<int:id>/",
        views.remove_cart,
        name="remove_cart"
    ),


    path(
        "update-cart/<int:id>/",
        views.update_cart,
        name="update_cart"
    ),

    path(
    "buy-now/<int:id>/",
    views.buy_now,
    name="buy_now"
),

]