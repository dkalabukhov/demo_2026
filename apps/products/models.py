
from django.db import models


class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = "categories"

    def __str__(self):
        return self.name


class Supplier(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = "suppliers"

    def __str__(self):
        return self.name


class Manufacturer(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        managed = False
        db_table = "manufacturers"

    def __str__(self):
        return self.name


class Unit(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20, unique=True)

    class Meta:
        managed = False
        db_table = "units"

    def __str__(self):
        return self.name


class Product(models.Model):
    article = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=150)
    unit = models.ForeignKey(
        Unit,
        on_delete=models.DO_NOTHING,
        db_column="unit_id",
        null=True,
    )
    price = models.DecimalField(max_digits=10, decimal_places=2)
    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.DO_NOTHING,
        db_column="supplier_id",
        null=True,
    )
    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete=models.DO_NOTHING,
        db_column="manufacturer_id",
        null=True,
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.DO_NOTHING,
        db_column="category_id",
        null=True,
    )
    discount = models.IntegerField(default=0)
    stock_quantity = models.IntegerField(default=0)
    description = models.TextField(null=True, blank=True)
    photo = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        managed = False
        db_table = "products"

    def __str__(self):
        return f"{self.article} — {self.name}"
