from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include
from django.views.generic import RedirectView
from rest_framework.routers import DefaultRouter

from shop import views as shop_views
from shop.api_views import ProductViewSet

# 12-Hafta, 5-topshiriq: router -> /api/shop/ va /api/shop/<id>/
router = DefaultRouter()
router.register('shop', ProductViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='products/', permanent=False)),  # Bosh sahifaga kirganda products/ ga yo'naltirish
    path('products/', include('shop.urls')),                           # 5-Hafta 3-topshiriq: 'products/' URL pattern

    # 8-Hafta: ro'yxatdan o'tish, login, logout
    path('accounts/signup/', shop_views.signup, name='signup'),
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

    # 12-Hafta: DRF API
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
]

# 11-Hafta, 5-topshiriq: development rejimida yuklangan fayllarni (media) ko'rsatish
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
