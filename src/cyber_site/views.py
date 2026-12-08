from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("MAIN");

def test_page(request):
    return render(request, "cyber_site/test.html");

def login_page(request):
    return render(request, "cyber_site/login.html");

def signup_page(request):
    return render(request, "cyber_site/signup.html");

def profile_page(request):
    return render(request, "cyber_site/profile.html");
