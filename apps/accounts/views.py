from django.shortcuts import render, redirect

from .forms import LoginForm
from .models import User


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            login = form.cleaned_data["login"]
            password = form.cleaned_data["password"]

            user = User.objects.select_related("role").filter(
                login=login,
                password=password,
            ).first()

            if user:
                request.session["user_id"] = user.id
                request.session["user_name"] = user.full_name
                request.session["user_role"] = user.role.name

                request.session.save()


                return redirect("home")

            form.add_error(None, "Неверный логин или пароль.")

    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    request.session.flush()
    return redirect("home")