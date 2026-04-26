from django.db import models
from django.core.validators import (
    FileExtensionValidator, MaxValueValidator, MinValueValidator,
    MinLengthValidator,
)
from django.contrib.auth import get_user_model

from .services import generate_images
import grocery_store.constants as constants
from grocery_store.models import TimeStampedModel


User = get_user_model()


class NameSlugModel(models.Model):
    """Абстрактная модель с названием и слагом."""
    name = models.CharField(
        max_length=constants.MAX_LEN_NAME,
        validators=[
            MinLengthValidator(
                constants.MIN_LEN_NAME,
                message=(
                    f'Имя должно быть не меньше {constants.MIN_LEN_NAME}'
                )
            ),
        ],
        verbose_name='Название'
    )
    slug = models.SlugField(unique=True, verbose_name='Slug')

    def __str__(self):
        return self.name

    def __repr__(self):
        return f'{self.__class__.__name__}(id={self.id}, name={self.name})'

    class Meta:
        abstract = True


class Category(TimeStampedModel, NameSlugModel):
    """Модель для категорий."""

    slug = models.SlugField(unique=True, verbose_name='Slug')
    image = models.ImageField(
        upload_to=constants.TO_CATEGORIES, verbose_name='Изображение',
        blank=True, null=True, validators=[
            FileExtensionValidator(['jpg', 'jpeg', 'png'])
        ],
    )

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class SubCategory(TimeStampedModel, NameSlugModel):
    """Модель для подкатегорий."""

    image = models.ImageField(
        upload_to=constants.TO_SUBCATEGORIES, verbose_name='Изображение',
        blank=True, null=True,  validators=[
            FileExtensionValidator(['jpg', 'jpeg', 'png'])
        ],
    )
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name='subcategories',
        verbose_name='Категория',
    )

    class Meta:
        verbose_name = 'Подкатегория'
        verbose_name_plural = 'Подкатегории'
        constraints = [
            models.UniqueConstraint(
                fields=['category', 'slug'],
                name='unique_category_and_slug'
            )
        ]


class Product(TimeStampedModel, NameSlugModel):
    """Модель для продуктов."""

    price = models.DecimalField(
        max_digits=constants.MAX_DIGITS,
        decimal_places=constants.DECIMAL_PLACES,
        validators=[
            MinValueValidator(    
                constants.MIN_PRICE, message='Цена должна быть положительной'
            )
        ],
        verbose_name='Цена'
    )
    subcategory = models.ForeignKey(
        SubCategory, on_delete=models.CASCADE, related_name='products',
        verbose_name='Подкатегория'
    )
    image = models.ImageField(
        upload_to=f'{constants.TO_PRODUCTS}/original',
        verbose_name='Изображение',
        blank=True, null=True,
        validators=[
            FileExtensionValidator(constants.IMAGE_EXTENSIONS)
        ],
    )

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        constraints = [
            models.UniqueConstraint(
                fields=['subcategory', 'slug'],
                name='unique_subcategory_and_slug'
            )
        ]

    def save(self, *args, **kwargs):
        is_new = self.pk
        super().save(*args, **kwargs)

        if is_new is None and self.image:
            generate_images(self.image.path)


class ShoppingCart(TimeStampedModel):
    """Модель для корзины."""
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='shopping_cart',
        verbose_name='Пользователь'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='Продукт'
    )
    quantity = models.PositiveIntegerField(
        default=constants.DEFAULT_QUANTITY,
        validators=[
            MinValueValidator(constants.MIN_QUANTITY),
            MaxValueValidator(constants.MAX_QUANTITY),
        ],
        verbose_name='Количество продуктов',
    )

    class Meta:
        verbose_name = 'Корзина'
        verbose_name_plural = 'Корзина'
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'product'],
                name='unique_user_and_product'
            )
        ]
