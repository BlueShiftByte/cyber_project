from datetime import datetime
import uuid
from django.contrib.auth.models import User
from django.db import models

class Account(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    description = models.TextField()
    created_time = models.DateTimeField(default=datetime.now)

class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    poster = models.ForeignKey(Account, on_delete=models.CASCADE)
    title = models.TextField(default="")
    content = models.TextField(default="")
    created_time = models.DateTimeField(default=datetime.now)
    liked_by = models.ManyToManyField(Account, related_name="liked_posts")
