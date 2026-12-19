
from django.db import models


class Role(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        managed = False
        db_table = "roles"

    def __str__(self):
        return self.name


class User(models.Model):
    id = models.AutoField(primary_key=True)
    role = models.ForeignKey(
        Role,
        on_delete=models.DO_NOTHING,
        db_column="role_id",
    )
    full_name = models.CharField(max_length=150)
    login = models.CharField(max_length=150, unique=True)
    password = models.TextField()

    class Meta:
        managed = False
        db_table = "users"

    def __str__(self):
        return self.full_name
