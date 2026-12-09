from datetime import datetime

from django.contrib.auth.models import User
from django.db import models

class Account(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    description = models.TextField()
    created_time = models.DateTimeField(default=datetime.now)

class Post(models.Model):
    poster = models.ForeignKey(Account, on_delete=models.CASCADE)
    title = models.TextField(default="")
    content = models.TextField(default="")
    created_time = models.DateTimeField(default=datetime.now)
    likes = models.IntegerField(default=0)
