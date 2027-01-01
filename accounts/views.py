from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

from .forms import RegisterForm

from django.contrib.auth.decorators import login_required


def register(request):
    if request.method == "POST":
        forms = RegisterForm(request.POST)

        if forms.is_valid():
            forms.save()
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request, user)
            return redirect("home")

    return render(request, "accounts/login.html")


@login_required
def home(request):
    return render(request, "accounts/home.html")
