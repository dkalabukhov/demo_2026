from django import forms

from .models import Order


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order

        fields = [
            "order_date",
            "delivery_date",
            "pickup_point",
            "user",
            "pickup_code",
            "status",
        ]

        labels = {
            "order_date": "Дата заказа",
            "delivery_date": "Дата доставки",
            "pickup_point": "Пункт выдачи",
            "user": "Клиент",
            "pickup_code": "Код получения",
            "status": "Статус",
        }

        widgets = {
            "order_date": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
            "delivery_date": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
        }