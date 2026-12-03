from rest_framework import viewsets
from .models import Category, Menu
from .serializers import CategorySerializer, MenuSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class MenuViewSet(viewsets.ModelViewSet):
    queryset = Menu.objects.select_related('category')
    serializer_class = MenuSerializer