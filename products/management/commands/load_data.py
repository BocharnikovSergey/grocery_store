import csv
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from products.models import Category, SubCategory, Product


class Command(BaseCommand):
    help = 'Загружает категории, подкатегории и продукты в БД.'

    def load_data(self, path_file, model):

        if not path_file.exists():
            self.stdout.write(self.style.ERROR('Файл не найден'))
            return

        with open(path_file, 'r', encoding='UTF-8') as file_csv:
            reader = csv.DictReader(file_csv)
            for data in reader:
                try:
                    item = model.objects.create(**data)
                    item.save()
                except Exception as error:
                    raise CommandError(
                        'Что-то пошло не так.\n'
                        f'{data} не добавлен.\nОшибка {error}')
                self.stdout.write(
                    self.style.SUCCESS(f'{data} успешно добавлен')
                )

    def handle(self, *args, **kwargs):
        path = Path(settings.BASE_DIR, 'data')
        model_file = (
            (Category, 'categories.csv'),
            (SubCategory, 'subcategories.csv'),
            (Product, 'products.csv')
        )
        for model, file_name in model_file:
            self.load_data(path / file_name, model)
