from django.db import models
from apps.authors.models import Author
from .choices import BookGenre

class Book(models.Model):
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=20, choices=BookGenre.CHOICES)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")
    published_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
