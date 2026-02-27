from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter
from django.db.models import Sum
from .models import Product, Category          # 👈 add Category here
from .serializers import ProductSerializer, CategorySerializer  # 👈 add CategorySerializer here


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [SearchFilter]           # 👈 add this line
    search_fields = ['name']                   # 👈 add this line

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        products = Product.objects.filter(stock__lt=5)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def total_stock(self, request):
        total = Product.objects.aggregate(Sum('stock'))
        return Response({"total_stock": total['stock__sum']})


# 👇 Just add this new class below your existing code
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer