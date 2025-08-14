from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from borrow.models import Borrow
from borrow.serializers import BorrowBookSerializer,CreateBorrowBookSerializer,UpdateBorrowBookSerializer
# Create your views here.


class BorrowBookView(ModelViewSet):
    queryset = Borrow.objects.select_related('book').all()
    serializer_class = BorrowBookSerializer
        

    # def get_serializer_class(self):
    #     if self.request.method == 'POST':
    #         return CreateBorrowBookSerializer
    #     if self.request.method == 'PATCH':
    #         return UpdateBorrowBookSerializer
    #     return BorrowBookSerializer
        


