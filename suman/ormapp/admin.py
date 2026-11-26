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