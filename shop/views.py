from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView

from .forms import ProductForm, OrderForm, SignUpForm
from .models import Product, Order


# 4-Hafta, 3-topshiriq: Function-based view (FBV)
# 7-Hafta, 5-topshiriq: select_related() bilan kategoriya nomini birga olish
# 8-Hafta, 5-topshiriq: @login_required bilan himoyalangan
@login_required
def product_list(request):
    products = Product.objects.select_related('category').all()
    context = {
        'products': products,
        'view_type': 'Function-based View (FBV)',
    }
    return render(request, 'shop/product_list.html', context)


# 4-Hafta, 5-topshiriq: Class-based view (CBV)
class ProductListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'shop/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.select_related('category').all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['view_type'] = 'Class-based View (CBV - ListView)'
        return context


# 5-Hafta, 4-topshiriq: Dinamik URL orqali bitta ob'ektni ko'rsatuvchi Detail view
def product_detail(request, id):
    product = get_object_or_404(Product.objects.select_related('category'), id=id)
    return render(request, 'shop/product_detail.html', {
        'product': product,
        'order_form': OrderForm(product=product),
    })


# 6-Hafta, 4-topshiriq: GET da formani ko'rsatish, POST da is_valid() bilan qabul qilish
# 11-Hafta, 4-topshiriq: request.FILES orqali rasmni qabul qilish
@login_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f"“{product.name}” qo'shildi.")
            return redirect('shop:product_detail', id=product.id)
    else:
        form = ProductForm()
    return render(request, 'shop/product_form.html', {'form': form, 'title': "Yangi mahsulot qo'shish"})


# 14-Hafta, 4-topshiriq: tahrirlash formasi
@login_required
def product_update(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Mahsulot yangilandi.")
            return redirect('shop:product_detail', id=product.id)
    else:
        form = ProductForm(instance=product)
    return render(request, 'shop/product_form.html', {
        'form': form, 'title': f"Tahrirlash: {product.name}", 'product': product,
    })


# 14-Hafta: buyurtma berish (Order)
@login_required
def order_create(request, id):
    product = get_object_or_404(Product, id=id)
    if request.method != 'POST':
        return redirect('shop:product_detail', id=product.id)
    form = OrderForm(request.POST, product=product)
    if form.is_valid():
        order = form.save(commit=False)
        order.user = request.user
        order.product = product
        order.save()
        product.stock -= order.quantity
        product.save(update_fields=['stock'])
        messages.success(request, f"Buyurtma #{order.pk} qabul qilindi.")
        return redirect('shop:my_orders')
    return render(request, 'shop/product_detail.html', {'product': product, 'order_form': form})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).select_related('product', 'product__category')
    return render(request, 'shop/my_orders.html', {'orders': orders})


# 10-Hafta, 4-topshiriq: static fayllar (rasm, video, logotip) sahifasi
def about(request):
    return render(request, 'shop/about.html')


# 8-Hafta, 3-topshiriq: ro'yxatdan o'tish sahifasi
def signup(request):
    if request.user.is_authenticated:
        return redirect('shop:product_list_fbv')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            return redirect('shop:product_list_fbv')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})
