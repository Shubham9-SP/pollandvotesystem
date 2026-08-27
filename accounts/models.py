from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Stores additional information for each Django User.
    """

    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    profile_image = models.ImageField(
        upload_to="profile/",
        default="profile/default.png",
        blank=True,
        null=True
    )

    phone_number = models.CharField(
        max_length=15,
        blank=True
    )

    date_of_birth = models.DateField(
        blank=True,
        null=True
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=True
    )

    address = models.TextField(
        blank=True
    )

    city = models.CharField(
        max_length=100,
        blank=True
    )

    state = models.CharField(
        max_length=100,
        blank=True
    )

    country = models.CharField(
        max_length=100,
        default="India"
    )

    postal_code = models.CharField(
        max_length=10,
        blank=True
    )

    bio = models.TextField(
        blank=True
    )

    website = models.URLField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.user.username

    @property
    def full_name(self):
        return f"{self.user.first_name} {self.user.last_name}".strip()

    @property
    def total_polls_created(self):
        """
        Returns the number of polls created by the user.
        """
        if hasattr(self.user, "poll_set"):
            return self.user.poll_set.count()
        return 0

    @property
    def total_votes(self):
        """
        Returns the number of votes cast by the user.
        """
        if hasattr(self.user, "vote_set"):
            return self.user.vote_set.count()
        return 0