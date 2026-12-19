from django.db.models import Q
from django.shortcuts import render, redirect

from .models import Order


def order_list(request):
    user_role = request.session.get("user_role")

    # Доступ только менеджеру и администратору
    if user_role not in ["Менеджер", "Администратор"]:
        return redirect("home")

    orders = Order.objects.select_related(
        "user",
        "pickup_point",
    ).prefetch_related(
        "orderitem_set__product",
    )

    # Поиск
    search = request.GET.get("search", "").strip()

    if search:
        orders = orders.filter(
            Q(user__full_name__icontains=search)
            | Q(status__icontains=search)
            | Q(id__icontains=search)
        )

    # Фильтрация по статусу
    status = request.GET.get("status", "").strip()

    if status:
        orders = orders.filter(status=status)

    # Сортировка
    sort = request.GET.get("sort", "").strip()

    if sort == "date_asc":
        orders = orders.order_by("order_date")
    elif sort == "date_desc":
        orders = orders.order_by("-order_date")
    elif sort == "number":
        orders = orders.order_by("id")

    statuses = (
        Order.objects.exclude(status__isnull=True)
        .exclude(status="")
        .values_list("status", flat=True)
        .distinct()
    )

    context = {
        "orders": orders,
        "statuses": statuses,
    }

    return render(request, "orders/order_list.html", context)