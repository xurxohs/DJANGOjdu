from rest_framework import viewsets

from .models import Product
from .serializers import ProductSerializer


# 12-Hafta, 4-topshiriq: ProductViewSet
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category').all()
    serializer_class = ProductSerializer
