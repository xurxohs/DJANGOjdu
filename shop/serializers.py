from rest_framework import serializers

from .models import Product


# 12-Hafta, 4-topshiriq: ProductSerializer
class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True, default=None)

    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'stock', 'category', 'category_name', 'image']
