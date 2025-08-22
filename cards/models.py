from django.db import models
from django.core.validators import MinValueValidator

class Card(models.Model):
    name = models.CharField(max_length=100)
    card_type = models.CharField(max_length=50)
    price = models.DecimalField(
        max_digits=6, decimal_places=2,
        validators=[MinValueValidator(0.01)]  # Price must be positive
    )
    image = models.ImageField(upload_to="cards/", blank=True, null=True)
    description = models.TextField(blank=True, null=True) 

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', blank=True, null=True)

    def __str__(self):
        return self.name