from django.contrib.auth import authenticate, login
from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, "cyber_site/main.html");

def test_page(request):
    return render(request, "cyber_site/test.html");

def signup_page(request):
    return render(request, "cyber_site/signup.html");

def profile_page(request):
    return render(request, "cyber_site/profile.html");
