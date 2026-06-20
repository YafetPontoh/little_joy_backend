from django.urls import path
from . import views

urlpatterns = [
    # Rute untuk tabel daftar produk & form tambah
    path('api/products/', views.ProductList.as_view(), name='product-list'),
    
    # Rute untuk halaman detail produk tunggal
    path('api/products/<int:pk>/', views.ProductDetail.as_view(), name='product-detail'),
]