import os

from django.conf import settings
from rest_framework import serializers

from .models import Category, SubCategory, Product, ShoppingCart
import grocery_store.constants as constants


class SubCategorySerializer(serializers.ModelSerializer):
    """Сериализатор для подкатегорий."""

    class Meta:
        model = SubCategory
        fields = ('id', 'name', 'slug', 'image')


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор для категорий."""
    subcategories = SubCategorySerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ('id', 'name', 'slug', 'image', 'subcategories',)


class ProductSerializer(serializers.ModelSerializer):
    """Сериализатор для продуктов."""
    category = serializers.CharField(source='subcategory.category.name')
    subcategory = serializers.CharField(source='subcategory.name')
    images = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = (
            'id', 'name', 'slug', 'category', 'subcategory', 'price', 'images'
        )

    def get_images(self, obj):

        request = self.context.get('request')

        if not obj.image or not obj.image.name or not request:
            return []

        filename = os.path.basename(obj.image.name)

        return [
            request.build_absolute_uri(
                (
                    f'{settings.MEDIA_URL}'
                    f'{constants.TO_PRODUCTS}/{size}/{filename}'
                )
            )
            for size in constants.SIZES_IMAGE.keys()
        ]


class ShoppingCartSerializer(serializers.ModelSerializer):

    product_price = serializers.DecimalField(
        max_digits=constants.MAX_DIGITS,
        decimal_places=constants.DECIMAL_PLACES,
        coerce_to_string=False,
        read_only=True,
    )

    class Meta:
        model = ShoppingCart
        fields = ('id', 'product', 'quantity', 'product_price')

    def create(self, validated_data):
        quantity = validated_data.get('quantity', constants.DEFAULT_QUANTITY)
        request = self.context.get('request')
        product = validated_data.get('product')
        if not request or not request.user:
            raise serializers.ValidationError(
                {'user': 'Пользователь не авторизован'}
            )
        item, created = ShoppingCart.objects.get_or_create(
            product=product,
            user=request.user,
            defaults={'quantity': quantity}
        )
        if not created:
            item.quantity += quantity
            item.save()
        return item

    def update(self, instance, validated_data):
        quantity = validated_data.get('quantity', instance.quantity)
        instance.quantity = quantity
        instance.product_price = quantity * instance.product.price
        instance.save()
        return instance
