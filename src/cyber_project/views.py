from django.contrib.auth import authenticate, login
from django.shortcuts import render
from django.http import HttpResponse

def create_account_view(request):
    return render(request, template_name="cyber_site/signup.html")