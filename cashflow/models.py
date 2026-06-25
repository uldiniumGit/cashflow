from django.db import models
from django.core.exceptions import ValidationError


class Status(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Статус"
    )

    class Meta:
        verbose_name = "Статус"
        verbose_name_plural = "Статусы"
        ordering = ["name"]

    def __str__(self):
        return self.name


class OperationType(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Тип"
    )

    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Категория"
    )

    operation_type = models.ForeignKey(
        OperationType,
        on_delete=models.CASCADE,
        related_name="categories",
        verbose_name="Тип"
    )

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        unique_together = ("name", "operation_type")
        ordering = ["name"]

    def __str__(self):
        return self.name


class SubCategory(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Подкатегория"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="subcategories",
        verbose_name="Категория"
    )

    class Meta:
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"
        unique_together = ("name", "category")
        ordering = ["name"]

    def __str__(self):
        return self.name


class CashFlowRecord(models.Model):
    created_at = models.DateField(
        verbose_name="Дата"
    )

    status = models.ForeignKey(
        Status,
        on_delete=models.PROTECT,
        verbose_name="Статус"
    )

    operation_type = models.ForeignKey(
        OperationType,
        on_delete=models.PROTECT,
        verbose_name="Тип"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        verbose_name="Категория"
    )

    subcategory = models.ForeignKey(
        SubCategory,
        on_delete=models.PROTECT,
        verbose_name="Подкатегория"
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name="Сумма"
    )

    comment = models.TextField(
        blank=True,
        null=True,
        verbose_name="Комментарий"
    )

    class Meta:
        verbose_name = "Запись ДДС"
        verbose_name_plural = "Записи ДДС"
        ordering = ["-created_at", "-id"]

    def clean(self):
        if self.category.operation_type_id != self.operation_type_id:
            raise ValidationError(
                "Выбранная категория не относится к выбранному типу."
            )

        if self.subcategory.category_id != self.category_id:
            raise ValidationError(
                "Выбранная подкатегория не относится к выбранной категории."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.created_at} | "
            f"{self.amount} ₽"
        )
