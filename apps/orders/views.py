from django.shortcuts import render, redirect, get_object_or_404

from django.db.models import Q
from django.shortcuts import render, redirect

from .form import OrderForm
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

def order_create(request):
    if request.session.get("user_role") != "Администратор":
        return redirect("home")

    if request.method == "POST":
        form = OrderForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("orders:order_list")
    else:
        form = OrderForm()

    return render(
        request,
        "orders/order_form.html",
        {
            "form": form,
            "title": "Добавление заказа",
        },
    )


def order_update(request, order_id):
    if request.session.get("user_role") != "Администратор":
        return redirect("home")

    order = get_object_or_404(Order, id=order_id)

    if request.method == "POST":
        form = OrderForm(request.POST, instance=order)

        if form.is_valid():
            form.save()
            return redirect("orders:order_list")
    else:
        form = OrderForm(instance=order)

    return render(
        request,
        "orders/order_form.html",
        {
            "form": form,
            "title": "Редактирование заказа",
        },
    )


def order_delete(request, order_id):
    if request.session.get("user_role") != "Администратор":
        return redirect("home")

    order = get_object_or_404(Order, id=order_id)

    if request.method == "POST":
        order.delete()
        return redirect("orders:order_list")

    return render(
        request,
        "orders/order_confirm_delete.html",
        {"order": order},
    )