from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("testpage", views.test_page, name="testpage"),
    path("login", views.login_page, name="login"),
    path("signup", views.signup_page, name="signup"),
    path("profile/", views.profile_page, name="profile"),
]
