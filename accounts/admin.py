from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html

from .models import UserProfile


admin.site.unregister(User)
admin.site.register(User, UserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """
    Admin configuration for UserProfile.
    """

    list_display = (
        "id",
        "profile_picture",
        "user",
        "phone_number",
        "city",
        "country",
        "created_at",
    )

    list_display_links = (
        "id",
        "user",
    )

    search_fields = (
        "user__username",
        "user__email",
        "phone_number",
        "city",
        "country",
    )

    list_filter = (
        "gender",
        "country",
        "created_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
        "profile_picture",
    )

    ordering = (
        "-created_at",
    )

    fieldsets = (

        ("User Information", {
            "fields": (
                "user",
                "profile_picture",
                "profile_image",
            )
        }),

        ("Personal Information", {
            "fields": (
                "phone_number",
                "date_of_birth",
                "gender",
                "bio",
            )
        }),

        ("Address", {
            "fields": (
                "address",
                "city",
                "state",
                "country",
                "postal_code",
            )
        }),

        ("Website", {
            "fields": (
                "website",
            )
        }),

        ("System Information", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )

    def profile_picture(self, obj):
        """
        Display profile image preview in Django Admin.
        """
        if obj.profile_image:
            return format_html(
                '<img src="{}" width="60" height="60" '
                'style="border-radius:50%; object-fit:cover;" />',
                obj.profile_image.url
            )
        return "No Image"

    profile_picture.short_description = "Profile"