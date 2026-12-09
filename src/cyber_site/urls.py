from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("testpage", views.test_page, name="testpage"),
    path("post/create/", views.create_post, name="create_post"),
    path("post/<post_id>/", views.post_view, name="post_view"),
    path("post/<post_id>/edit/", views.post_edit_view, name="post_edit_view"),
    path("post/<post_id>/delete/", views.post_delete_view, name="post_delete_view"),
    path("user/<account_name>/", views.profile_view, name="profile_view"),
]
