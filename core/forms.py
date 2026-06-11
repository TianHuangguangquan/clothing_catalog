from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "title",
            "description",
            "slug",
            "category",
            "specs",
            "tags",
            "price",
            "stock",
            "rating",
            "is_published",
            "is_available",
            "release_date"]
        widgets = {
            "tags": forms.CheckboxSelectMultiple,
            "description": forms.Textarea(attrs={"rows": 4}),
            "release_date": forms.DateInput(attrs={"type": "date"})}
        labels = {
            "title": "product name",
            "description": "description",
            "slug": "Slug",
            "category": "category",
            "specs": "clothing specifications",
            "tags": "tags",
            "price": "price",
            "stock": "stock quantity",
            "rating": "rating",
            "is_published": "published",
            "is_available": "available for purchase",
            "release_date": "release date"}