from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from .models import Product, Stock
from .serializers import ProductSerializer, StockSerializer


class DefaultPagination(PageNumberPagination):
    """Пагинация по умолчанию"""
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet для продуктов.
    Поддерживает поиск по названию и описанию.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = DefaultPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'description']


class StockViewSet(viewsets.ModelViewSet):
    """
    ViewSet для складов.
    Поддерживает фильтрацию по продуктам (ID или название/описание).
    """
    queryset = Stock.objects.all()
    serializer_class = StockSerializer
    pagination_class = DefaultPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['products']
    search_fields = ['address']

    def get_queryset(self):
        """
        Дополнительная фильтрация по продуктам.
        Позволяет искать склады по названию или описанию продукта.
        """
        queryset = super().get_queryset()
        
        # Поиск складов с определенным продуктом по названию/описанию
        products_query = self.request.query_params.get('products')
        
        if products_query:
            # Пробуем найти продукты по ID
            try:
                product_id = int(products_query)
                queryset = queryset.filter(products__id=product_id)
            except ValueError:
                # Если не ID, то ищем по названию или описанию
                queryset = queryset.filter(
                    Q(products__title__icontains=products_query) |
                    Q(products__description__icontains=products_query)
                ).distinct()
        
        return queryset
