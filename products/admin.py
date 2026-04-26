from django.contrib import admin

from .models import Category, SubCategory, Product, ShoppingCart


class BaseAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'created_at')
    list_display_links = ('name', 'slug')
    list_filter = ('created_at',)
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(Category)
class CategoryAdmin(BaseAdmin):
    pass


@admin.register(SubCategory)
class SubCategoryAdmin(BaseAdmin):
    search_fields = BaseAdmin.search_fields + ('category__name',)


@admin.register(Product)
class ProductAdmin(BaseAdmin):

    list_display = BaseAdmin.list_display + (
        'price', 'subcategory', 'get_category'
    )

    def get_category(self, obj):
        return obj.subcategory.category.name

    get_category.short_description = 'Категория'


@admin.register(ShoppingCart)
class ShoppingCartAdmin(admin.ModelAdmin):

    list_display = (
        'user', 'product', 'quantity', 'created_at'
    )
    list_display_links = ('user', 'product',)
    list_filter = ('created_at',)
    search_fields = ('user',)
    ordering = ('user',)
