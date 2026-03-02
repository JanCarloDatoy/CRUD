from django.urls import path
from .views import ProductCRUDView

urlpatterns = [
    path('products/', ProductCRUDView.as_view(), name='product-list-create'),
    path('products/<int:product_id>/', ProductCRUDView.as_view(), name='product-detail'),
]
