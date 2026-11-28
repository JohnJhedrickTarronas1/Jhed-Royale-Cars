from django.shortcuts import render
from rest_framework import viewsets
from .models import CarProduct
from .serializers import CarProductSerializer


class CarProductViewSet(viewsets.ModelViewSet):
    queryset = CarProduct.objects.all().order_by('id')
    serializer_class = CarProductSerializer


def storefront_view(request):
    return render(request, 'store/index.html')
