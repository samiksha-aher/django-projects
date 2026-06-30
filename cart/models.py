from django.db import models
from store.models import Book
from django.contrib.auth.models import User


class Cart(models.Model):

    user=models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    book=models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )


    quantity=models.IntegerField(
        default=1
    )


    def total(self):

        return self.book.price*self.quantity