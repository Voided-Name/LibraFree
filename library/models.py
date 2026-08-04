from django.db import models


class Author(models.Model):
    author_name = models.CharField(max_length=255)

    def __str__(self):
        return self.author_name

class Book(models.Model):
    title = models.CharField(max_length=255)
    isbn = models.CharField(max_length=17)
    description = models.TextField()
    publication_date = models.DateField()
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True)
    date_added = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
