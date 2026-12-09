from datetime import datetime, timezone
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.http import Http404
from cyber_site.models import Post
from django.contrib.auth.models import User


def index(request):
    posts = Post.objects.all()
    return render(request, "cyber_site/main.html", context={"posts" : posts});

def test_page(request):
    return render(request, "cyber_site/test.html");

def signup_page(request):
    return render(request, "cyber_site/signup.html");

def profile_view(request, account_name):
    account_to_view = None
    account_posts = []
    try:
        user = User.objects.get(username=account_name)
        account_to_view = user.account
        account_posts = Post.objects.filter(poster=account_to_view)
    except Exception as e:
        pass
    if account_to_view is None:
        raise Http404
    return render(request, "cyber_site/profile_view.html", context={ "account" : account_to_view, "posts": account_posts});

@login_required
def create_post(request):
    if request.method == "POST":
        title = request.POST.get("post_title")
        content = request.POST.get("post_content")
        try:
            post = Post.objects.create(title=title, content=content, poster=request.user.account, likes=0, created_time=datetime.now(timezone.utc))
            print(f"Created post '{title}'")
            return redirect(f"/post/{post.id}")
        except Exception as e:
            pass
    return render(request, "cyber_site/create_post.html");

def post_view(request, post_id):
    post_to_view = None
    try:
        post_to_view = Post.objects.get(id=post_id)
    except Exception as e:
        pass
    if post_to_view is None:
        raise Http404
    return render(request, "cyber_site/post_view.html", context={ "post" : post_to_view});

@login_required
def post_edit_view(request, post_id):
    post_to_edit = None
    try:
        post_to_edit = Post.objects.get(id=post_id)
    except Exception as e:
        pass
    if post_to_edit is None:
        raise Http404
    if request.method == "POST":
        if request.user.id == post_to_edit.poster.id:
            title = request.POST.get("post_title")
            content = request.POST.get("post_content")
            post_to_edit.title = title
            post_to_edit.content = content
            post_to_edit.save()
            return redirect(f"/post/{post_id}")
        else:
            pass
        return redirect("/")
    return render(request, "cyber_site/post_edit_view.html", context={ "post" : post_to_edit});

@login_required
def post_delete_view(request, post_id):
    print("delete")
    if request.method == "POST":
        post_to_delete = None
        try:
            post_to_delete = Post.objects.get(id=post_id)
        except Exception as e:
            pass
        if post_to_delete is None:
            raise Http404
        if request.user.id == post_to_delete.poster.id:
            post_to_delete.delete()
        else:
            pass
        return redirect("/")
    
    return redirect("/")
    