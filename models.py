from django.db import models

from django.contrib.auth.models import AbstractUser

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=100)

class Income(models.Model):
    title = models.CharField(max_length=100)
    user = models.ForeignKey('expense.User', on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True) 
    amount = models.DecimalField(max_digits=10, decimal_places=2)  

class Expense(models.Model):
    user = models.ForeignKey('expense.User',on_delete=models.CASCADE)
    category = models.ForeignKey(Category,on_delete=models.PROTECT)
    title = models.CharField(max_length=150)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()

 
class User(AbstractUser):
    phone_number = models.CharField(max_length=15, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True) 
    date_joined = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    def __str__(self):
         return self.username 
   
       
        
  

