from django.db import models
from django.conf import settings
from products.models import Product
from decimal import Decimal

class Order(models.Model):
    ORDER_STATUS=[
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20,choices=ORDER_STATUS,default='pending')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    def update_total(self):
        total = Decimal('0.00')

        items = self.items.all()

        for item in items:
            total += item.quantity * item.price_at_order_time
        
        self.total_price = total
        self.save()
    def __str__(self):
        return f"Order #{self.id} - {self.status}"


    #### order item to compute price per item 
class OrderItem(models.Model):
    order= models.ForeignKey('Order',on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product,on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    price_at_order_time = models.DecimalField(max_digits=10,decimal_places=2)

    class Meta:
        unique_together =('order', 'product')

    ##automating  by overriding internal save and delete
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.order.update_total()

    def delete(self, *args, **kwargs):
        order=self.order
        super().delete(*args, **kwargs)
        order.update_total()

    def __str__(self):
        return f"Order {self.order.id} - {self.product.name}"

