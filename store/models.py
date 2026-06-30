from django.db import models


class Book(models.Model):

    CATEGORY_CHOICES = [

        ("Fiction","Fiction"),
        ("Programming","Programming"),
        ("Self Help","Self Help"),

    ]


    title = models.CharField(
        max_length=200
    )


    author = models.CharField(
        max_length=200
    )


    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )


    description = models.TextField(
        blank=True
    )


    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )


    image = models.ImageField(
        upload_to="books/"
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    is_bestseller = models.BooleanField(default=False)

    def __str__(self):

        return self.title