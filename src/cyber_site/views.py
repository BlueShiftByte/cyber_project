from datetime import datetime, timezone
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.shortcuts import render
from django.http import HttpResponse
from cyber_site.models import Post

def index(request):
    posts = Post.objects.all()
    return render(request, "cyber_site/main.html", context={"posts" : posts});

def test_page(request):
    return render(request, "cyber_site/test.html");

def signup_page(request):
    return render(request, "cyber_site/signup.html");

def profile_page(request):
    return render(request, "cyber_site/profile.html");

@login_required
def create_post(request):
    if request.method == 'POST':
        title = request.POST.get("post_title")
        content = request.POST.get("post_content")
        try:
            post = Post.objects.create(title=title, content=content, poster=request.user.account, likes=0, created_time=datetime.now(timezone.utc))
            print(f"Created post '{title}'")
        except Exception as e:
            pass
    return render(request, "cyber_site/create_post.html");
