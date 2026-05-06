from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth import get_user_model

from .forms import CustomUserCreationForm

User = get_user_model()


def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.role = "user"
            user.is_banned = False

            user.save()

            login(request, user)
            return redirect("home")
        else:
            print(form.errors)
    else:
        form = CustomUserCreationForm()

    return render(request, "register.html", {"form": form})


def banned_page(request):
    return render(request, "banned.html")


def profile(request, username):
    user = get_object_or_404(User, username=username)

    return render(request, "profile.html", {
        "profile_user": user
    })