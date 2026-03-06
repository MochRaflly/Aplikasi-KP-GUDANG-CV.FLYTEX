from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('create/', views.order_create, name='order_create'),
    path('<int:pk>/', views.order_detail, name='order_detail'),
    path('admin/', views.order_admin_list, name='order_admin_list'),
    path('admin/<int:pk>/process/', views.order_process, name='order_process'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
]
