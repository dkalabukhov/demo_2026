from django.shortcuts import render


def home(request):
    context = {
        "user_name": request.session.get("user_name"),
        "user_role": request.session.get("user_role"),
    }

    return render(request, "home.html", context)