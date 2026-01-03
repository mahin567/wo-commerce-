from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.cart_remove, name='cart_remove'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('ajax-search/', views.ajax_search, name='ajax_search'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
]