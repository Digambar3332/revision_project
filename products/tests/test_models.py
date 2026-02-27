import pytest
from products.models import Product, Category

@pytest.mark.django_db
def test_category_creation():
    cat = Category.objects.create(name="Electronics")
    assert cat.name == "Electronics"

@pytest.mark.django_db
def test_product_creation():
    cat = Category.objects.create(name="Electronics")
    product = Product.objects.create(name="Laptop", price=999, stock=10, category=cat)
    assert product.name == "Laptop"

@pytest.mark.django_db
def test_product_price():
    product = Product.objects.create(name="Phone", price=500, stock=5)
    assert product.price == 500

@pytest.mark.django_db
def test_product_stock_update():
    product = Product.objects.create(name="Tab", price=300, stock=20)
    product.stock = 15
    product.save()
    assert product.stock == 15

@pytest.mark.django_db
def test_product_delete():
    product = Product.objects.create(name="Watch", price=200, stock=8)
    product_id = product.id
    product.delete()
    assert not Product.objects.filter(id=product_id).exists()
