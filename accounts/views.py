from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .forms import LoginForm, ProfileUpdateForm, UserRegistrationForm, UserUpdateForm
from .models import UserProfile


# ---------------------------
# REGISTER
# ---------------------------
def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard:dashboard")

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect("accounts:login")
    else:
        form = UserRegistrationForm()

    return render(request, "registration/register.html", {"form": form})


# ---------------------------
# LOGIN
# ---------------------------
def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard:dashboard")

    form = LoginForm(data=request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect("dashboard:dashboard")
        messages.error(request, "Invalid username or password")

    return render(request, "registration/login.html", {"form": form})


# ---------------------------
# LOGOUT
# ---------------------------
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect("accounts:login")


# ---------------------------
# PROFILE VIEW
# ---------------------------
@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    return render(request, "registration/profile.html", {"profile": profile})


# ---------------------------
# EDIT PROFILE
# ---------------------------
@login_required
def edit_profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Profile updated successfully")
            return redirect("accounts:profile")
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=profile)

    return render(
        request,
        "registration/edit_profile.html",
        {"user_form": user_form, "profile_form": profile_form},
    )


# ---------------------------
# CHANGE PASSWORD
# ---------------------------
@login_required
def change_password_view(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Password changed successfully")
            return redirect("accounts:profile")
    else:
        form = PasswordChangeForm(request.user)

    return render(request, "registration/change_password.html", {"form": form})