from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=255, null=False, blank=False)
    parent_category = models.ForeignKey(
        "self", on_delete=models.CASCADE, blank=True, null=True
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Brand(models.Model):
    name = models.CharField(
        max_length=255, null=False, blank=False, verbose_name="Наименование"
    )
    country = models.CharField(
        max_length=255, null=False, blank=False, verbose_name="Страна"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Бренд"
        verbose_name_plural = "Бренды"


class Product(models.Model):
    name = models.CharField(max_length=255, null=False, blank=False)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(decimal_places=2, max_digits=9, null=False, blank=False)
    image_url = models.URLField(null=False, blank=False)

    def __str__(self):
        return self.name

    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, null=False, blank=False)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, null=False, blank=False
    )

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"
