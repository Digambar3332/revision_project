import pytest
from products.models import Product

@pytest.mark.django_db
def test_create_product():
    product = Product.objects.create(name="Test", price=100, stock=5)
    assert product.name == "Test"