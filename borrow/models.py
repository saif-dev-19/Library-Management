from django.db import models
from users.models import User
from books.models import Book




class Borrow(models.Model):
    BORROWED = 'Borrowed'
    RETURNED = 'Returned'
    OVERDUE = 'Overdue'

    STATUS_CHOICES = [
        (BORROWED,"Borrowed"),
        (RETURNED, "Returned"),
        (OVERDUE, "Overdue")
    ]

    user = models.ForeignKey(User,on_delete=models.CASCADE, related_name="borrows")
    book = models.ForeignKey(Book,on_delete=models.CASCADE, related_name="borrows")
    borrow_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null = True, blank= True)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES, default=BORROWED)