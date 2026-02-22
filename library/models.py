from django.db import models

# 📌 მოდელები
# შექმენით მხოლოდ 2 მოდელი:

# 📘 Author
# name

# email

# 📗 Book
# title

# description

# author (ForeignKey Author-ზე)

# published_at

class Author(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name
    
class Book(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    published_at = models.DateField()

    def __str__(self):
        return self.title

