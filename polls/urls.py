from django.urls import path
from . import views

app_name = "polls"

urlpatterns = [
    path("", views.poll_list, name="poll_list"),
    path("create/", views.create_poll, name="create_poll"),
    path("<int:poll_id>/", views.poll_detail, name="poll_detail"),
    path("<int:poll_id>/vote/", views.vote, name="vote"),
        path("<int:poll_id>/edit/", views.edit_poll, name="edit_poll"),
        path("<int:poll_id>/delete/", views.delete_poll, name="delete_poll"),
    path("categories/", views.category_list, name="category_list"),
    path("categories/create/", views.create_category, name="create_category"),
        path("categories/<int:category_id>/edit/", views.edit_category, name="edit_category"),
        path("categories/<int:category_id>/delete/", views.delete_category, name="delete_category"),
]