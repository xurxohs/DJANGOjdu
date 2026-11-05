import pytest
from django.contrib.auth.models import User
from django.urls import reverse

from shop.models import Product


@pytest.fixture
def user(db):
    return User.objects.create_user(username="tester", password="StrongPass123!")


# 13-Hafta, 5-topshiriq: ro'yxat view'i uchun test (client fixture)
@pytest.mark.django_db
def test_product_list_status_200(client, user):
    Product.objects.create(name="Olma", price=100, stock=10)
    client.force_login(user)
    response = client.get(reverse('shop:product_list_fbv'))
    assert response.status_code == 200
    assert "Olma" in response.content.decode()


@pytest.mark.django_db
def test_product_list_requires_login(client):
    response = client.get(reverse('shop:product_list_fbv'))
    assert response.status_code == 302
    assert reverse('login') in response.url


@pytest.mark.django_db
def test_product_create_invalid_price_shows_error(client, user):
    client.force_login(user)
    response = client.post(reverse('shop:product_create'), {'name': 'X', 'price': '-5', 'stock': '1'})
    assert response.status_code == 200
    assert "Narx 0 dan katta" in response.content.decode()
    assert Product.objects.count() == 0


@pytest.mark.django_db
def test_api_list_and_detail(client):
    product = Product.objects.create(name="API mahsulot", price=50, stock=3)
    assert client.get('/api/shop/').status_code == 200
    response = client.get(f'/api/shop/{product.id}/')
    assert response.status_code == 200
    assert response.json()['name'] == "API mahsulot"
