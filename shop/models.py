from django.conf import settings
from django.db import models


# 7-Hafta, 3-topshiriq: bog'liq model (ForeignKey orqali Product bilan bog'langan)
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Kategoriya nomi")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['name']


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Mahsulot nomi")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    stock = models.IntegerField(default=0, verbose_name="Ombordagi soni")
    # 7-Hafta: One-to-Many bog'lanish
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='products', verbose_name="Kategoriya",
    )
    # 11-Hafta, 3-topshiriq: ImageField (nomi: image)
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Rasm")

    # 7-Hafta, 4-topshiriq: __str__ metodi
    def __str__(self):
        return f"{self.name} ({self.price} so'm)"

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ['id']


# 14-Hafta: Onlayn do'kon — Product, Category, Order
class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Yangi'),
        ('paid', "To'langan"),
        ('shipped', "Jo'natilgan"),
        ('done', 'Yakunlangan'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                             related_name='orders', verbose_name="Foydalanuvchi")
    product = models.ForeignKey(Product, on_delete=models.CASCADE,
                                related_name='orders', verbose_name="Mahsulot")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Soni")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='new', verbose_name="Holati")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    @property
    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"Buyurtma #{self.pk}: {self.product.name} x {self.quantity}"

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ['-created_at']
