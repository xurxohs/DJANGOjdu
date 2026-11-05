from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    # 4-Hafta (3-topshiriq) & 5-Hafta (3-topshiriq): Function-based view ro'yxat sahifasi
    path('', views.product_list, name='product_list_fbv'),

    # 4-Hafta (5-topshiriq): Class-based view (ListView) ro'yxat sahifasi
    path('cbv/', views.ProductListView.as_view(), name='product_list_cbv'),

    # 6-Hafta / 11-Hafta: qo'shish formasi (rasm yuklash bilan)
    path('add/', views.product_create, name='product_create'),

    # 5-Hafta (4-topshiriq): Dinamik URL path converter (<int:id>) orqali detail sahifa
    path('<int:id>/', views.product_detail, name='product_detail'),

    # 14-Hafta: tahrirlash va buyurtma
    path('<int:id>/edit/', views.product_update, name='product_update'),
    path('<int:id>/order/', views.order_create, name='order_create'),
    path('orders/', views.my_orders, name='my_orders'),

    # 10-Hafta: static fayllar sahifasi
    path('about/', views.about, name='about'),
]
