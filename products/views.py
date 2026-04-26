from django.contrib.auth import get_user_model
from django.db.models import Sum, F, DecimalField, ExpressionWrapper, Value
from django.db.models.functions import Coalesce
from rest_framework import status
from rest_framework.viewsets import GenericViewSet, ReadOnlyModelViewSet
from rest_framework.mixins import (
    CreateModelMixin, UpdateModelMixin, DestroyModelMixin
)
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category, Product, ShoppingCart
from .serializers import (
    CategorySerializer, ProductSerializer, ShoppingCartSerializer
)
from grocery_store.permissions import IsOwner


User = get_user_model()


class CategoryViewSet(ReadOnlyModelViewSet):
    """Вьюсет для категорий."""
    queryset = Category.objects.prefetch_related(
        'subcategories'
    ).order_by('slug')
    serializer_class = CategorySerializer
    lookup_field = 'slug'


class ProductViewSet(ReadOnlyModelViewSet):
    """Вьюсет для продукта."""
    queryset = Product.objects.select_related(
        'subcategory__category'
    ).order_by('slug')
    serializer_class = ProductSerializer
    lookup_field = 'slug'
    ordering = ('slug',)


class ShoppingCartViewSet(
    CreateModelMixin,
    UpdateModelMixin,
    DestroyModelMixin,
    GenericViewSet
):
    serializer_class = ShoppingCartSerializer
    permission_classes = (IsOwner,)
    pagination_class = None
    http_method_names = ['get', 'post', 'delete', 'patch']

    def get_queryset(self):
        return (
            ShoppingCart.objects.select_related('product')
            .filter(user=self.request.user).annotate(
                product_price=ExpressionWrapper(
                    F('quantity') * F('product__price'),
                    output_field=DecimalField()
                )
            )
        )

    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        summary = queryset.aggregate(
            total_quantity=Coalesce(Sum('quantity'), Value(0)),
            total_price=Coalesce(
                Sum('product_price'), Value(0,  output_field=DecimalField())
            )
        )
        return Response({
            'products': serializer.data,
            'summary': {
                'total_quantity': summary.get('total_quantity'),
                'total_price': summary.get('total_price')
            }
        })

    @action(detail=False, methods=['delete'])
    def clear(self, request):
        shopping_cart = self.get_queryset()
        shopping_cart.delete()

        return Response(
            {'message': 'Корзина очищена.'},
            status=status.HTTP_204_NO_CONTENT
        )
