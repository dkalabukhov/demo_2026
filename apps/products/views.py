from django.shortcuts import render

from .models import Product


def product_list(request):
    products = Product.objects.select_related(
        "category",
        "manufacturer",
        "supplier",
        "unit",
    )

    # Проверяем роль пользователя
    user_role = request.session.get("user_role")

    is_client = user_role == "Авторизированный клиент"

    # Для авторизованного клиента доступны дополнительные функции
    if is_client:
        search = request.GET.get("search", "")
        category = request.GET.get("category", "")
        sort = request.GET.get("sort", "")

        if search:
            products = products.filter(name__icontains=search)


        if category.isdigit():
            products = products.filter(category_id=int(category))
            print("Выбранная категория:", category)
            print("Количество товаров:", products.count())

        if sort == "price_asc":
            products = products.order_by("price")
        elif sort == "price_desc":
            products = products.order_by("-price")
        elif sort == "name":
            products = products.order_by("name")

    categories = None

    if is_client:
        from .models import Category
        categories = Category.objects.all()

    selected_category = request.GET.get("category", "")

    context = {
        "products": products,
        "categories": categories,
        "is_client": is_client,
        "selected_category": selected_category,
    }


    return render(request, "products/product_list.html", context)