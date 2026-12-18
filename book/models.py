from django.db import models


class Book(models.Model):
    class Book(models.Model):
        class Cover(models.Model):
            HARD = "HARD", "Hardcover"
            SOFT = "SOFT", "Softcover"

        title = models.CharField(max_length=255)
        author = models.CharField(max_length=255)
        cover = models.CharField(
            max_length=10, choices=Cover.choices, default=Cover.HARD
        )
        inventory = models.PositiveIntegerField()
        daily_fee = models.DecimalField(max_digits=10, decimal_places=2)

        class Meta:
            ordering = ["title"]

        def __str__(self):
            return f"{self.title} by {self.author}"
