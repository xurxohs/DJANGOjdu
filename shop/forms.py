from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Product, Order


# 6-Hafta, 3-topshiriq + 11-Hafta, 4-topshiriq: Product modeliga mos ModelForm (rasm bilan)
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'price', 'stock', 'image']

    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise forms.ValidationError("Narx 0 dan katta bo'lishi kerak.")
        return price

    def clean_stock(self):
        stock = self.cleaned_data['stock']
        if stock < 0:
            raise forms.ValidationError("Ombordagi soni manfiy bo'lishi mumkin emas.")
        return stock


# 14-Hafta: buyurtma formasi
class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['quantity']

    def __init__(self, *args, product=None, **kwargs):
        self.product = product
        super().__init__(*args, **kwargs)

    def clean_quantity(self):
        qty = self.cleaned_data['quantity']
        if qty < 1:
            raise forms.ValidationError("Kamida 1 dona buyurtma qiling.")
        if self.product is not None and qty > self.product.stock:
            raise forms.ValidationError(f"Omborda faqat {self.product.stock} dona bor.")
        return qty


# 8-Hafta, 3-topshiriq: UserCreationForm asosida ro'yxatdan o'tish
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=False, label="Email")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')
