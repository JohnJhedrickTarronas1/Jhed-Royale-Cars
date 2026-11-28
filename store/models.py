from django.db import models


class CarProduct(models.Model):
    CATEGORY_CHOICES = [
        ('Sedan', 'Sedan'),
        ('SUV', 'SUV'),
        ('Sports', 'Sports'),
        ('Electric', 'Electric'),
        ('Pickup', 'Pickup'),
    ]

    name = models.CharField(max_length=120)
    brand = models.CharField(max_length=80)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default='Sedan')
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    stock = models.PositiveIntegerField(default=1)
    transmission = models.CharField(max_length=30, default='Automatic')
    fuel_type = models.CharField(max_length=30, default='Gasoline')
    image_url = models.URLField(blank=True)
    image_file = models.ImageField(upload_to='cars/', blank=True, null=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.year} {self.brand} {self.name}"
