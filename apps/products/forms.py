from django import forms

from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product

        fields = [
            "article",
            "name",
            "unit",
            "price",
            "supplier",
            "manufacturer",
            "category",
            "discount",
            "stock_quantity",
            "description",
            "photo",
        ]

        labels = {
            "article": "Артикул",
            "name": "Название",
            "unit": "Единица измерения",
            "price": "Цена",
            "supplier": "Поставщик",
            "manufacturer": "Производитель",
            "category": "Категория",
            "discount": "Скидка (%)",
            "stock_quantity": "Количество на складе",
            "description": "Описание",
            "photo": "Фотография",
        }