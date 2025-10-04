from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('product/<str:pk>/', views.product_detail, name='product_detail'),
    path('api/product/<str:pk>/', views.product_api, name='product_api'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('api/create-order/', views.create_order, name='create_order'),
]
