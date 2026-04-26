import pytest
from django.core.management import call_command
from django.conf import settings
from django.urls import reverse
from rest_framework.test import APIClient

from products.models import Product, ShoppingCart


@pytest.fixture(scope='session', autouse=True)
def load_test_data(django_db_blocker):
    """Автоматически загружает данные перед всеми тестами."""
    with django_db_blocker.unblock():
        original_db_name = settings.DATABASES['default']['NAME']
        settings.DATABASES['default']['NAME'] = ':memory:'
        call_command('migrate')
        call_command('load_data')
    yield
    with django_db_blocker.unblock():
        settings.DATABASES['default']['NAME'] = original_db_name


@pytest.fixture
def user_without_cart(django_user_model):
    return django_user_model.objects.create_user(
        username='user_without_cart',
        email='user_without_cart@example.com',
        password='user_without_cart'
    )


@pytest.fixture
def user_with_cart(django_user_model):
    return django_user_model.objects.create_user(
        username='user_with_cart',
        email='user_with_cart@example.com',
        password='user_with_cart'
    )


@pytest.fixture
def user(django_user_model):
    return django_user_model.objects.create_user(
        username='user',
        email='user@example.com',
        password='user'
    )


@pytest.fixture
def auth_user_without_cart(user_without_cart):
    client = APIClient()
    client.force_authenticate(user_without_cart)
    return client


@pytest.fixture
def auth_user_with_cart(user_with_cart):
    client = APIClient()
    client.force_authenticate(user_with_cart)
    return client


@pytest.fixture
def sample_product():
    """Создаёт тестовый товар из уже загруженных данных."""
    return Product.objects.first()


@pytest.fixture
def create_shopping_cart(sample_product, user_with_cart, user):
    """Добавляет данные в корзину для двух пользователей."""
    ShoppingCart.objects.create(
        product=sample_product, quantity=2, user=user_with_cart
    )
    ShoppingCart.objects.create(
        product=sample_product, quantity=2, user=user
    )
    return None


@pytest.fixture
def url_shopping_cart():
    return reverse('shoppingcart-list')
