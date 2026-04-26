from http import HTTPStatus

import pytest

from products.models import ShoppingCart


@pytest.mark.django_db
def test_create_cart_item_success(
    auth_user_with_cart, user_with_cart, sample_product, url_shopping_cart
):
    """Cоздания элемента корзины."""

    response = auth_user_with_cart.post(url_shopping_cart, {
        'product': sample_product.id,
        'quantity': 2
    }, format='json')
    assert response.status_code == HTTPStatus.CREATED

    data = response.json()
    assert data['quantity'] == 2
    assert data['product'] == sample_product.id
    assert ShoppingCart.objects.filter(
        user=user_with_cart,
        product=sample_product
    ).exists()


@pytest.mark.django_db
def test_list_shopping_cart(
    auth_user_with_cart, user_with_cart, create_shopping_cart,
    url_shopping_cart
):
    """Проверяет, что в рользователь видит только свои товары."""
    response = auth_user_with_cart.get(url_shopping_cart)
    assert response.status_code == HTTPStatus.OK

    data = response.json()
    assert 'products' in data, 'Ответ должен содеражать поле products'
    products = data.get('products')
    assert isinstance(products, list)
    for product in products:
        assert (
            ShoppingCart.objects.filter(
                id=product.get('id'), user=user_with_cart
            ).exists()
        ), 'Продукт не принадлежит пользователю.'

    assert 'summary' in data, 'Ответ должен содеражать поле summary'
    summary = data.get('summary')
    assert 'total_quantity' in summary, (
        'Ответ должен содеражать поле total_quantity'
    )
    assert 'total_price' in summary, 'Ответ должен содеражать поле total_price'
    assert summary['total_quantity'] > 0, (
        'total_quantity должен быть положительным'
    )
    assert summary['total_price'] >= 0, (
        'total_price не может быть отрицательным'
    )


def test_empty_shopping_cart(auth_user_without_cart, url_shopping_cart):
    """Пользователь без элементов в корзине получает корректный ответ."""

    response_empty = auth_user_without_cart.get(url_shopping_cart)

    empty_data = response_empty.json()
    assert 'products' in empty_data, 'Ответ должен содержать поле products'
    empty_products = empty_data['products']
    assert len(empty_products) == 0, (
        'Пользователь без корзины должен видеть пустой список товаров'
    )

    assert 'summary' in empty_data, (
        'Поле summary должно присутствовать даже в пустой корзины'
    )
    empty_summary = empty_data['summary']
    assert (
        'total_quantity' in empty_summary
        and empty_summary['total_quantity'] == 0
        ), 'total_quantity для пустой корзины должен быть 0'
    assert (
        'total_price' in empty_summary
        and empty_summary['total_price'] == 0
        ), 'total_price для пустой корзины должен быть 0'
