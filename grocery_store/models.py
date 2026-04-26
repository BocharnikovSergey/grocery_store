from django.db import models


class TimeStampedModel(models.Model):
    """
    Абстрактная модель.
    Добавляет к модели дату создания и последнего изменения.
    """
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Дата и время создания'
    )
    updated_at = models.DateTimeField(
        auto_now_add=False,
        auto_now=True,
        verbose_name='Дата и время измениния'
    )

    class Meta:
        abstract = True
