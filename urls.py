"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from expense.views import (
    RegisterView,
    CategoryListCreateView,
    IncomeListCreateView,
    ExpenseListCreateView,
    IncomeDetailView,
    ExpenseDetailView
)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework_simplejwt.views import TokenBlacklistView
from expense.views import CategoryDetailView
from expense.views import DashboardView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', RegisterView.as_view()),
    path('categories/', CategoryListCreateView.as_view()),
    path('income/', IncomeListCreateView.as_view()),
    path('income/<int:pk>/', IncomeDetailView.as_view()),
    path('expense/', ExpenseListCreateView.as_view()),
    path('expense/<int:pk>/', ExpenseDetailView.as_view()),
    path('login/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('logout/', TokenBlacklistView.as_view()),
    path('category/<int:pk>/', CategoryDetailView.as_view()),
    path('dashboard/', DashboardView.as_view()),
]
