from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Poll(models.Model):

    STATUS_CHOICES = (
        ("draft", "Draft"),
        ("active", "Active"),
        ("closed", "Closed"),
    )

    VISIBILITY_CHOICES = (
        ("public", "Public"),
        ("private", "Private"),
    )

    title = models.CharField(max_length=255)
    question = models.TextField()
    description = models.TextField(blank=True)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    start_date = models.DateTimeField()
    end_date = models.DateTimeField()

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="draft")
    visibility = models.CharField(max_length=10, choices=VISIBILITY_CHOICES, default="public")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    @property
    def total_votes(self):
        return self.vote_set.count()


class Choice(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.poll.title} - {self.choice_text}"


class Vote(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE)
    choice = models.ForeignKey(Choice, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    voted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("poll", "user")  # IMPORTANT: prevents duplicate voting

    def __str__(self):
        return f"{self.user.username} voted {self.choice.choice_text}"