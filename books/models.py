from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
class Author(models.Model):
    name = models.CharField(max_length=100)
    bio_graphy = models.TextField()

    def __str__(self):
        return f"Author {self.name}"

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name="books")
    isbn = models.CharField(max_length=13, unique=True)
    category =models.ForeignKey(Category,on_delete=models.CASCADE, related_name="books")
    published_year = models.IntegerField()
    total_copies = models.PositiveIntegerField()
    available_copies = models.PositiveIntegerField()

    def __str__(self):
        return self.title




