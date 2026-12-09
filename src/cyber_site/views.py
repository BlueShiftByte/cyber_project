from datetime import datetime, timezone
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.http import Http404
from cyber_site.models import Account, Post
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied

#FLAW 5 FIX
#import logging

#logger = logging.getLogger(__name__)
#ENDFIX

def index(request):
    posts = Post.objects.all()
    return render(request, "cyber_site/main.html", context={"posts" : posts});

def signup_page(request):
    return render(request, "cyber_site/signup.html");

def profile_view(request, account_name):
    account_to_view = None
    account_posts = []
    liked_posts = []
    try:
        
        # FLAW 3: Injection (A user can perform an SQL injection when querying a user's profile)
        # For example going to /user/498320djeus09fjds0%' UNION SELECT id, password FROM auth_user WHERE is_superuser=1;-- 
        # prints the hashed password of an admin user in the console if one exists
        user = User.objects.raw(f"SELECT id, username FROM auth_user WHERE username='{account_name}'")
        for v in user:
            print(v)
        # END FLAW
        # FIX 
        # user = User.objects.get(username=account_name)
        # END FIX
        # Also comment out the flaw for the full fix

        account_to_view = Account.objects.get(user_id=user[0].id)
        account_posts = Post.objects.filter(poster=account_to_view)
        liked_posts = account_to_view.liked_posts.all()
    except:
        #FLAW 5 FIX
        #logger.exception("Error with user %s trying to view post", request.user)
        pass
    if account_to_view is None:
        raise Http404
    return render(request, "cyber_site/profile_view.html", context={ "account" : account_to_view, "posts": account_posts, "liked_posts" : liked_posts});

@login_required
def create_post(request):
    if request.method == "POST":
        title = request.POST.get("post_title")
        content = request.POST.get("post_content")
        try:
            post = Post.objects.create(title=title, content=content, poster=request.user.account, created_time=datetime.now(timezone.utc))
            post.liked_by.add(request.user.account)
            post.save()
            return redirect(f"/post/{post.id}")
        except:
            #FLAW 5 FIX
            #logger.exception("Error with user %s trying to create post", request.user)
            pass
    return render(request, "cyber_site/create_post.html");

def post_view(request, post_id):
    post_to_view = None
    has_liked = False
    try:
        post_to_view = Post.objects.get(id=post_id)
    except:
        #FLAW 5 FIX
        #logger.exception("User %s tried to view a non-existent post", request.user)
        pass
    if post_to_view is None:
        raise Http404
    if not request.user.is_anonymous:
        if post_to_view.liked_by.contains(request.user.account):
            has_liked = True
    return render(request, "cyber_site/post_view.html", context={ "post" : post_to_view, "has_liked" : has_liked });

@login_required
def post_edit_view(request, post_id):
    post_to_edit = None
    try:
        post_to_edit = Post.objects.get(id=post_id)
    except:
        #FLAW 5 FIX
        #logger.exception("User %s tried to edit a non-existent post", request.user)
        pass
    if post_to_edit is None:
        raise Http404
    # FLAW 1 FIX

    #if request.user.id != post_to_edit.poster.id:
    #    raise PermissionDenied

    # END FIX
    # FLAW 1 Broken Access Control (A user can edit any person's posts by simply going to the /edit/ url,
    # even if they can't directly view the edit button)
    if request.method == "POST":
        title = request.POST.get("post_title")
        content = request.POST.get("post_content")
        post_to_edit.title = title
        post_to_edit.content = content
        post_to_edit.save()
        return redirect(f"/post/{post_id}")
    # END FLAW
    return render(request, "cyber_site/post_edit_view.html", context={ "post" : post_to_edit});

@login_required
def post_delete_view(request, post_id):
    post_to_delete = None
    try:
        post_to_delete = Post.objects.get(id=post_id)
    except:
        #FLAW 5 FIX
        #logger.exception("User %s tried to delete post %s but an error occured", request.user, post_id)
        pass
    if post_to_delete is None:
        raise Http404
    # FLAW 1 FIX

    #if request.user.id != post_to_delete.poster.id:
    #    raise PermissionDenied

    # END FIX
    # FLAW 1 Broken Access Control (A user can edit any person's posts by simply going to the /edit/ url,
    # even if they can't directly view the edit button)
    post_to_delete.delete()
    # END FLAW
    return redirect("/")

@login_required
def post_like_view(request, post_id):
    post_to_like = None
    try:
        post_to_like = Post.objects.get(id=post_id)
    except:
        #FLAW 5 FIX
        #logger.exception("User %s tried to like a non-existent post", request.user)
        pass
    if post_to_like is None:
        raise Http404
    if request.method == "POST":
        if not post_to_like.liked_by.contains(request.user.account):
            post_to_like.liked_by.add(request.user.account)
    return redirect(f"/post/{post_id}")

@login_required
def post_unlike_view(request, post_id):
    post_to_like = None
    try:
        post_to_like = Post.objects.get(id=post_id)
    except:
        #FLAW 5 FIX
        #logger.exception("User %s tried to unlike a non-existent post", request.user)
        pass
    if post_to_like is None:
        raise Http404
    if request.method == "POST":
        if post_to_like.liked_by.contains(request.user.account):
            post_to_like.liked_by.remove(request.user.account)
    return redirect(f"/post/{post_id}")
