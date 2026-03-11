from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render


class UserLoginView(LoginView):
    template_name = "users/login.html"


class UserLogoutView(LogoutView):
    pass


@login_required
def profile_view(request):
    return render(request, "users/profile.html")


@login_required
def user_list_view(request):
    return render(request, "users/user_list.html")
