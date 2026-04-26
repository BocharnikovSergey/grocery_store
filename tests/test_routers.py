from http import HTTPStatus

import pytest
from django.urls import reverse


@pytest.mark.django_db
@pytest.mark.parametrize(
    'url_name,expected_status',
    [
        ('category-list', HTTPStatus.OK),
        ('product-list', HTTPStatus.OK),
        ('shoppingcart-list', HTTPStatus.UNAUTHORIZED),
    ]
)
def test_urls_for_anonymous_user(client, url_name, expected_status):
    """Проверяет статусы страниц для анноминого пользователя."""
    url = reverse(url_name)
    response = client.get(url)
    assert response.status_code == expected_status
