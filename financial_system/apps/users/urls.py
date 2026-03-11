from django.urls import path

from .views import UserLoginView, UserLogoutView, profile_view, user_list_view

app_name = "users"

urlpatterns = [
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("profile/", profile_view, name="profile"),
    path("users/", user_list_view, name="list"),
]
