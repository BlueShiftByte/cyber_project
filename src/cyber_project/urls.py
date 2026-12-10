"""
URL configuration for cyber_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    path("", include("cyber_site.urls")),
    #path('admin/', admin.site.urls),
    path('account/login/', views.login_view, name="login"),
	path('account/logout/', LogoutView.as_view(next_page='/')),
    path('account/create/', views.create_account_view, name="create_account"),
    path('account/settings/', views.account_settings_view, name="account_settings"),
    path('account/delete/', views.delete_account_view, name="delete_account"),
    path('account/change_password/', views.change_password_view, name="change_password"),
]
