from rest_framework import serializers
from .models import CarProduct


class CarProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarProduct
        fields = '__all__'
