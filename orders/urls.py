from django.urls import path
from . import views


urlpatterns = [

    path(
        "checkout/",
        views.checkout,
        name="checkout"
    ),

    path(
        "checkout/success/",
        views.success,
        name="success"
    ),

    path(
        "my-orders/",
        views.my_orders,
        name="my_orders"
    ),

]