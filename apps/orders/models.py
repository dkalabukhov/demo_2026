from django.db import models

from apps.accounts.models import User
from apps.products.models import Product


class PickupPoint(models.Model):
    id = models.IntegerField(primary_key=True)
    address = models.TextField()

    class Meta:
        managed = False
        db_table = "pickup_points"

    def __str__(self):
        return self.address


class Order(models.Model):
    id = models.IntegerField(primary_key=True)

    order_date = models.DateField()
    delivery_date = models.DateField(null=True, blank=True)

    pickup_point = models.ForeignKey(
        PickupPoint,
        on_delete=models.DO_NOTHING,
        db_column="pickup_point_id",
    )

    user = models.ForeignKey(
        User,
        on_delete=models.DO_NOTHING,
        db_column="user_id",
    )

    pickup_code = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        managed = False
        db_table = "orders"

    def __str__(self):
        return f"Заказ №{self.id}"


class OrderItem(models.Model):
    id = models.AutoField(primary_key=True)

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        db_column="order_id",
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.DO_NOTHING,
        db_column="product_article",
    )

    quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = "order_items"
        unique_together = ("order", "product")

    def __str__(self):
        return f"{self.product.name} — {self.quantity}"