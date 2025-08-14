from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from books.models import Book,Category,Author
from books import serializers
from api.permission import IsAdminOrReadOnly

# Create your views here.


class ViewBooks(ModelViewSet):
    queryset = Book.objects.select_related('author').all()
    serializer_class = serializers.BookSerializer
    # permission_classes = [IsAdminOrReadOnly]




class ViewCategory(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = serializers.CategorySerializer


class ViewAuthor(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = serializers.AuthorSerializer