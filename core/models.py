# Create your models here.
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Category(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self): return self.name

class Tag(models.Model):
    name = models.CharField(max_length=30)
    def __str__(self): return self.name

class ClothingSpecs(models.Model):
    size = models.CharField(max_length=20)
    color = models.CharField(max_length=30)
    material = models.CharField(max_length=50, blank=True)
    gender = models.CharField(max_length=20,choices=[('male', 'male'),('female', 'femail')])
    season = models.CharField(max_length=20,choices=[('spring', 'spring'),('summer', 'summer'),('autumn', 'autumn'),('winter', 'winter')])
    def __str__(self): return f"{self.size}, {self.color}"

class Product(models.Model):
    title = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, default="No description")
    slug = models.SlugField(max_length=150, unique=True)
    # много товаров -> одна категория
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products')
    # один товар -> один характеристик
    specs = models.OneToOneField(
        ClothingSpecs,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='product')
    # много товаров -> много тегов
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='products')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])

    is_published = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    release_date = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name = "clothing product"
        verbose_name_plural = "clothing product"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title