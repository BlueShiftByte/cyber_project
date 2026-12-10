from datetime import datetime, timezone
import string
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.db import connection
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from cyber_site.models import Account
import sqlite3


#FLAW 5 FIX
#import logging

#logger = logging.getLogger("cyber_site")
#ENDFIX

def create_account_view(request):
    if request.method == "POST":
        un = request.POST.get("username_input")
        pw1 = request.POST.get("password_input")
        pw2 = request.POST.get("password_input2")
        try:
            u = User.objects.get(username=un)
        except User.DoesNotExist:
            if (pw1 == pw2):
                user = User.objects.create_user(username=un, password=pw1)
                user_account = Account.objects.create(user=user, description="Hello world!", created_time=datetime.now(timezone.utc))
                user = authenticate(request, username=un, password=pw1)
                #FLAW 5 FIX
                #logger.info("A new user %s has been created", un)
                if user is not None and user_account is not None:
                    login(request, user)
                return redirect("/")
        else:
            #FLAW 5 FIX
            #logger.exception("Something went wrong when trying to create account of name %s", un)
            pass
        #FLAW 5 FIX
        #logger.info("A new user %s tried to be created, but the user already exists", un)
    return render(request, template_name="cyber_site/signup.html")

def login_view(request):
    if request.method == "POST":
        un = request.POST.get("username_input")
        pw = request.POST.get("password_input")
        u = authenticate(request, username=un, password=pw)
        if u is not None:
            login(request, u)
            #logger.info("User %s logged in", un)
            return redirect("/")
        else:
            #FLAW 5 FIX
            #logger.warning("Unsuccesful login into user %s", un)
            pass
    return render(request, template_name="cyber_site/login.html")

@login_required
def account_settings_view(request):
    if request.method == "POST":
        u = User.objects.get(id=request.user.id)
        about_edit = request.POST.get("about_me_input")
        if about_edit is not None and u is not None:
            if str(about_edit).strip() is not string.whitespace:
                # FLAW 3 Injection
                # A user can edit their about me field with an sql injection and set everyones' description to specific users' password hash
                # That hash can then be broken
                # This can also be exploited more thoroughly, such as for shell access, but this is just an example
                # INJECTION: 
                # '; UPDATE cyber_site_account SET description=t2.password FROM (SELECT id, username, password FROM auth_user) as t2 WHERE t2.username="<USERNAMEHERE>"; --
                
                with connection.cursor() as cursor:
                    cursor.executescript(f"UPDATE cyber_site_account SET description = '{about_edit}' WHERE user_id={request.user.id};")
                # END FLAW 3

                # FIX FLAW 3

                # Instead of the above manual connection,
                # Use the commented out code below to use django's code to update the fields
                # Then the injection no longer works

                #account = u.account
                #account.description = about_edit
                #account.save()

                # END FLAW 3 FIX

                #FLAW 5 FIX
                #logger.info("User %s edited their about me", u.username)
                pass
    return render(request, template_name="cyber_site/account_settings.html")

@login_required
def delete_account_view(request):
    u = None
    account_to_view = None
    if request.method == "POST":
        try:
            u = User.objects.get(id=request.user.id)
            account_to_view = u.account
        except User.DoesNotExist:
            #FLAW 5 FIX
            #logger.exception("Something went wrong when trying to delete an account, user of id %s does not exist", request.user.id)
            pass
        except:
            #FLAW 5 FIX
            #logger.exception("Something went wrong when trying to delete the account of id %s", request.user.id)
            pass
        if account_to_view is not None and u is not None:
            name = u.username
            logout(request)
            account_to_view.delete()
            u.delete()
            #FLAW 5 FIX
            #logger.info("User of name %s has been deleted", name)
        else:
            return redirect("/")
    return render(request, template_name="cyber_site/delete_account.html")

@login_required
def change_password_view(request):
    if request.method == "POST":
        # FLAW 4: Identification and Authentication Failures (Unverified password change)
        new_pw = request.POST.get("new_password_input")
        new_pw2 = request.POST.get("new_password_input2")
        if new_pw == new_pw2:
            user = User.objects.get(id=request.user.id)
            user.set_password(new_pw)
            user.save()
            logout(request)
            #FLAW 5 FIX
            #logger.info("User of name %s has changed their password", user.username)
            return redirect("/account/login/") 
        # END FLAW 4

        # FIX FLAW 4
        #old_pw = request.POST.get("old_password_input")
        #new_pw = request.POST.get("new_password_input")
        #new_pw2 = request.POST.get("new_password_input2")
        #if request.user.check_password(old_pw):
        #    if new_pw == new_pw2:
        #        user = User.objects.get(id=request.user.id)
        #        user.set_password(new_pw)
        #        user.save()
        #        logout(request)
        # FLAW 5 FIX ONLY IF FIX FOR FLAW 4 IS BEING USED
        #        logger.info("User of name %s has changed their password", user.username)
        # END FIX 5
        #        return redirect("/account/login/")
        # END FLAW 4 FIX

    return render(request, template_name="cyber_site/change_password.html")
