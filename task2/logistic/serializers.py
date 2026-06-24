from rest_framework import serializers
from .models import Product, Stock, StockProduct


class ProductSerializer(serializers.ModelSerializer):
    """Сериализатор для продукта"""
    
    class Meta:
        model = Product
        fields = ['id', 'title', 'description']


class ProductPositionSerializer(serializers.ModelSerializer):
    """Сериализатор для позиции продукта на складе (вложенный)"""
    
    class Meta:
        model = StockProduct
        fields = ['product', 'quantity', 'price']


class StockSerializer(serializers.ModelSerializer):
    """Сериализатор для склада"""
    positions = ProductPositionSerializer(many=True)

    class Meta:
        model = Stock
        fields = ['id', 'address', 'positions']

    def create(self, validated_data):
        """Создание склада с продуктами"""
        # Извлекаем связанные данные о позициях продуктов
        positions = validated_data.pop('positions')

        # Создаем склад
        stock = super().create(validated_data)

        # Создаем связи продуктов со складом
        for position in positions:
            StockProduct.objects.create(stock=stock, **position)

        return stock

    def update(self, instance, validated_data):
        """Обновление склада с продуктами"""
        # Извлекаем связанные данные о позициях продуктов
        positions = validated_data.pop('positions')

        # Обновляем склад
        stock = super().update(instance, validated_data)

        # Обновляем или создаем связи продуктов со складом
        for position in positions:
            StockProduct.objects.update_or_create(
                stock=stock,
                product=position['product'],
                defaults={
                    'quantity': position['quantity'],
                    'price': position['price']
                }
            )

        return stock
