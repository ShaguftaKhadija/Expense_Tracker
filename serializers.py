from rest_framework import serializers
from .models import User,Category,Income,Expense

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','username','email','password','phone_number','city']
        extra_kwargs = {
            'password': {'write_only':True}
        }
    def create(self, validated_data):
        user =User.objects.create_user(**validated_data)
        return user
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model =Category
        fields = '__all__'

class IncomeSerializer(serializers.ModelSerializer):
    class Meta:
        model =Income
        fields ='__all__'
        read_only_fields =['user']


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model =Expense
        fields ='__all__'
        read_only_fields =['user']