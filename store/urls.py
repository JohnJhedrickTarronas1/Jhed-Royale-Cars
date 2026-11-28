from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import CarProductViewSet, storefront_view

router = DefaultRouter()
router.register(r'cars', CarProductViewSet, basename='car')

urlpatterns = [
    path('', storefront_view, name='storefront'),
    path('api/', include(router.urls)),
]
