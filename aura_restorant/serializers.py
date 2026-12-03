from rest_framework import serializers
from .models import Category, Menu

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','name' ]

class MenuSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source = 'category.name', read_only=True)
    class Meta:
        model = Menu
        fields = ['id', 'category', 'category_name', 'name', 'description', 'ingredients', 'photo', 'price', 'weight', 'is_available']