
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
