from rest_framework.routers import DefaultRouter
from django.urls import path, include

from .views import ProductViewSet, StockViewSet

router = DefaultRouter()
router.register('products', ProductViewSet)
router.register('stocks', StockViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
