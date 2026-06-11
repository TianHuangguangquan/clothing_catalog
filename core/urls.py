from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('add/', views.add_product, name='add_product'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('product/<int:pk>/delete/', views.delete_product, name='delete_product'),]