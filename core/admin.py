# Register your models here.
from django.contrib import admin
from .models import Product, Category, Tag, ClothingSpecs

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin): pass

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin): pass

@admin.register(ClothingSpecs)
class ClothingSpecsAdmin(admin.ModelAdmin): pass

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'category', 'stock', 'created_at')
    list_filter = ('category', 'tags', 'is_published', 'is_available')
    filter_horizontal = ('tags',)