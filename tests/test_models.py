import pytest

from shop.models import Category, Product


# 13-Hafta, 4-topshiriq: model testi
@pytest.mark.django_db
def test_product_create():
    product = Product.objects.create(name="Test telefon", price=1000, stock=5)
    assert product.name == "Test telefon"
    assert product.stock == 5
    assert str(product) == "Test telefon (1000 so'm)"


@pytest.mark.django_db
def test_product_category_relation():
    category = Category.objects.create(name="Elektronika")
    product = Product.objects.create(name="Noutbuk", price=5000, stock=2, category=category)
    assert product.category.name == "Elektronika"
    assert category.products.count() == 1
