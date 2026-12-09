from datetime import datetime, timezone
import string

from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth.models import User

from cyber_site.models import Account

def create_account_view(request):
    if request.method == 'POST':
        un1 = request.POST.get("username_input")
        pw1 = request.POST.get("password_input")
        pw2 = request.POST.get("password_input2")
        print(un1)
        print(pw1)
        print(pw2)
        try:
            u = User.objects.get(username=request.POST.get("username_input"))
        except User.DoesNotExist:
            if (pw1 == pw2):
                user = User.objects.create_user(username=un1, password=pw1)
                user_account = Account.objects.create(user=user, description="Hello world!", created_time=datetime.now(timezone.utc))
                print(f"User {un1} successfully created")
                return redirect("/")
    return render(request, template_name="cyber_site/signup.html")

def account_settings_view(request):
    if request.method == 'POST':
        u = User.objects.get(id=request.user.id)
        about_edit = request.POST.get("about_me_input")
        if about_edit is not None and u is not None:
            if str(about_edit).strip() is not string.whitespace:
                account = u.account
                print(f"Edit {u.username}'s about me to {about_edit}")
                account.description = about_edit
                account.save()
    return render(request, template_name="cyber_site/account_settings.html")
