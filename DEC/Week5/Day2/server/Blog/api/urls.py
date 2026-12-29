from django.urls import path
from  . import views

urlpatterns = [
    path('register/', views.register),
    path('login/', views.login),
    
    path('blogs/', views.get_blogs),
    path('blogs/create/', views.create_blog),
    path('blogs/<int:id>/', views.get_blog),
    path('blogs/user/<int:user_id>/', views.get_blogs_by_user),
]
