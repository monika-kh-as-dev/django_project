from django.db import models

# Create your models here.
from django.db import models
from .choices import AuthorType

class Author(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    type = models.CharField(max_length=20, choices=AuthorType.CHOICES, default=AuthorType.FICTION)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
