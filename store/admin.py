from django.contrib import admin
from .models import CarProduct


@admin.register(CarProduct)
class CarProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'brand', 'name', 'category', 'year', 'price', 'stock')
    list_filter = ('category', 'brand', 'fuel_type')
    search_fields = ('name', 'brand')
