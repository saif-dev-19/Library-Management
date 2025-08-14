from rest_framework import serializers
from borrow.models import Borrow

class BorrowBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Borrow
        fields = ['id','user','book','borrow_date','return_date','status']
        read_only_fields = ['user']

class CreateBorrowBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Borrow
        fields = ['user','book','borrow_date','return_date']
        read_only_fields = ['user']



class UpdateBorrowBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Borrow
        fields = ['status']