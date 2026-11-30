# Ex02 Django ORM Web Application
## Ref no.:26018167
### Date: 26-11-2026

## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
```
admin.py

from django.contrib import admin
from .models import Swiggy

class SwiggyAdmin(admin.ModelAdmin):
    list_display = (
        'order_id',
        'customer_name',
        'restaurant_name',
        'food_item',
        'price',
        'quantity',
        'phone',
        'email',
        'order_status'
    )
    
admin.site.register(Swiggy, SwiggyAdmin)

models.py

from django.db import models

class Swiggy(models.Model):
    order_id = models.CharField(max_length=20, primary_key=True)
    customer_name = models.CharField(max_length=100)
    restaurant_name = models.CharField(max_length=100)
    food_item = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    
    ORDER_STATUS = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Preparing', 'Preparing'),
        ('Ready', 'Ready for Pickup'),
        ('Out for Delivery', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    order_status = models.CharField(
        max_length=50,
        choices=ORDER_STATUS,
        default='Pending'
    )

    def __str__(self):
        return self.order_id


```


## OUTPUT
![alt text](<Screenshot 2026-11-26 183431.png>)
## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully