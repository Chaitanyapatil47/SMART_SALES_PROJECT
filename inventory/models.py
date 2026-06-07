# inventory/models.py
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    current_stock = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=10)

    def __str__(self):
        return self.name

class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    date = models.DateField()
    quantity_sold = models.IntegerField()

    def __str__(self):
        return f"{self.product.name} - {self.date}"