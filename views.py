from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import User, Category, Income, Expense
from .serializers import ( UserSerializer, CategorySerializer, IncomeSerializer,
    ExpenseSerializer)
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db import models

class RegisterView(generics.CreateAPIView):
    queryset =User.objects.all()
    serializer_class =UserSerializer
    permission_classes =[AllowAny]

class CategoryListCreateView(generics.ListCreateAPIView):
    queryset =Category.objects.all()
    serializer_class =CategorySerializer
    permission_classes =[IsAuthenticated]

class IncomeListCreateView(generics.ListCreateAPIView):
    serializer_class =IncomeSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ExpenseListCreateView(generics.ListCreateAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class IncomeDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class =IncomeSerializer
    permission_classes =[IsAuthenticated]

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

class ExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class =ExpenseSerializer
    permission_classes =[IsAuthenticated]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)      

class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]                         


class DashboardView(APIView):
    permission_classes =[IsAuthenticated]

    def get(self, request):
        total_income =Income.objects.filter(
            user=request.user
        ).aggregate(total=models.Sum('amount'))['total'] or 0

        total_expense =Expense.objects.filter(
            user=request.user
        ).aggregate(total=models.Sum('amount'))['total'] or 0

        balance =total_income - total_expense

        return Response({
            'total_income': total_income,
            'total_expense': total_expense,
            'balance': balance
        })    