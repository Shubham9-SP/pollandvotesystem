from django.shortcuts import render

from polls.models import Poll, Vote


def home(request):
    polls = Poll.objects.filter(status="active").order_by("-created_at")[:6]
    total_polls = Poll.objects.count()
    active_polls = Poll.objects.filter(status="active").count()
    total_votes = Vote.objects.count()
    return render(
        request,
        "home.html",
        {
            "polls": polls,
            "total_polls": total_polls,
            "active_polls": active_polls,
            "total_votes": total_votes,
        },
    )


def dashboard(request):
    latest_polls = Poll.objects.order_by("-created_at")[:5]
    recent_votes = Vote.objects.order_by("-voted_at")[:5]
    total_polls = Poll.objects.count()
    active_polls = Poll.objects.filter(status="active").count()
    user_votes = Vote.objects.filter(user=request.user).count() if request.user.is_authenticated else 0

    return render(
        request,
        "dashboard/dashboard.html",
        {
            "latest_polls": latest_polls,
            "recent_votes": recent_votes,
            "total_polls": total_polls,
            "active_polls": active_polls,
            "user_votes": user_votes,
        },
    )