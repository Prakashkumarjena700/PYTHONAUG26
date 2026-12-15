from django.urls import path
from . import views

urlpatterns = [
   path('', views.home),
   path('products/', views.products),
   path('products/<int:product_id>/', views.productDetails),
]
