from django.contrib import admin

from .models import Category, Choice, Poll, Vote


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")


@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "created_by", "status", "visibility", "created_at")
    list_filter = ("status", "visibility", "category")
    search_fields = ("title", "question", "created_by__username")


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ("poll", "choice_text")


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ("poll", "choice", "user", "voted_at")
    search_fields = ("poll__title", "user__username")
