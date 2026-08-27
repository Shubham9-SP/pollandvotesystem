from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.forms import inlineformset_factory
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

from .models import Poll, Choice, Vote, Category
from django.db.models import Count, Q
import json
from .forms import PollForm, ChoiceForm, CategoryForm


# -------------------------
# POLL LIST
# -------------------------
def poll_list(request):
    """
    List polls with search and filters.
    Supported GET params:
    - q: search query (title/question/description)
    - category: category id
    - status: draft/active/closed
    - mine: if '1', show only polls created by current user
    - order: 'latest' (default) or 'popular'
    """

    # annotate with a different name to avoid clashing with Poll.total_votes property
    qs = Poll.objects.annotate(votes_count=Count("vote"))

    # Search
    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(question__icontains=q) | Q(description__icontains=q))

    # Category filter
    category = request.GET.get("category")
    if category:
        try:
            qs = qs.filter(category_id=int(category))
        except ValueError:
            pass

    # Status filter (default: active when no filters provided)
    status = request.GET.get("status")
    if status:
        qs = qs.filter(status=status)
    else:
        # only show active by default
        if not q and not category and not request.GET.get("mine"):
            qs = qs.filter(status="active")

    # My polls filter
    if request.GET.get("mine") == "1" and request.user.is_authenticated:
        qs = qs.filter(created_by=request.user)

    # Ordering
    order = request.GET.get("order", "latest")
    if order == "popular":
        qs = qs.order_by("-votes_count", "-created_at")
    else:
        qs = qs.order_by("-created_at")

    categories = Category.objects.all()

    # Pagination
    page = request.GET.get("page", 1)
    paginator = Paginator(qs, 9)  # 9 polls per page
    try:
        polls_page = paginator.page(page)
    except PageNotAnInteger:
        polls_page = paginator.page(1)
    except EmptyPage:
        polls_page = paginator.page(paginator.num_pages)

    # preserve other query params when building page links
    params = request.GET.copy()
    if "page" in params:
        params.pop("page")
    querystring = params.urlencode()

    return render(request, "polls/poll_list.html", {"polls": polls_page, "paginator": paginator, "page_obj": polls_page, "categories": categories, "q": q, "selected_category": category, "selected_status": status, "order": order, "querystring": querystring})


# -------------------------
# CREATE POLL
# -------------------------
@login_required
def create_poll(request):
    ChoiceFormSet = inlineformset_factory(Poll, Choice, form=ChoiceForm, extra=3, min_num=2, validate_min=True, max_num=10, validate_max=True, can_delete=True)

    if request.method == "POST":
        form = PollForm(request.POST)
        formset = ChoiceFormSet(request.POST)
        if form.is_valid():
            poll = form.save(commit=False)
            poll.created_by = request.user
            poll.save()

            formset = ChoiceFormSet(request.POST, instance=poll)
            if formset.is_valid():
                formset.save()
                messages.success(request, "Poll created successfully")
                return redirect("polls:poll_list")
            else:
                messages.error(request, "Please correct the choice errors below.")
    else:
        form = PollForm()
        formset = ChoiceFormSet()

    return render(request, "polls/create_poll.html", {"form": form, "formset": formset})


def category_list(request):
    categories = Category.objects.all()
    return render(request, "polls/categories.html", {"categories": categories})


@login_required
def create_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Category created")
            return redirect("polls:category_list")
    else:
        form = CategoryForm()

    return render(request, "polls/create_category.html", {"form": form})


@login_required
def edit_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Category updated")
            return redirect("polls:category_list")
    else:
        form = CategoryForm(instance=category)

    return render(request, "polls/create_category.html", {"form": form, "category": category})


@login_required
def delete_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    if request.method == "POST":
        category.delete()
        messages.success(request, "Category deleted")
        return redirect("polls:category_list")

    return render(request, "polls/confirm_delete.html", {"object": category, "type": "Category"})


@login_required
def edit_poll(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    if poll.created_by != request.user:
        messages.error(request, "You do not have permission to edit this poll.")
        return redirect("polls:poll_detail", poll_id=poll.id)

    ChoiceFormSet = inlineformset_factory(Poll, Choice, form=ChoiceForm, extra=0, can_delete=True, min_num=2, validate_min=True)

    if request.method == "POST":
        form = PollForm(request.POST, instance=poll)
        formset = ChoiceFormSet(request.POST, instance=poll)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, "Poll updated")
            return redirect("polls:poll_detail", poll_id=poll.id)
    else:
        form = PollForm(instance=poll)
        formset = ChoiceFormSet(instance=poll)

    return render(request, "polls/edit_poll.html", {"form": form, "formset": formset, "poll": poll})


@login_required
def delete_poll(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    if poll.created_by != request.user:
        messages.error(request, "You do not have permission to delete this poll.")
        return redirect("polls:poll_detail", poll_id=poll.id)

    if request.method == "POST":
        poll.delete()
        messages.success(request, "Poll deleted")
        return redirect("polls:poll_list")

    return render(request, "polls/confirm_delete.html", {"object": poll, "type": "Poll"})


# -------------------------
# POLL DETAIL
# -------------------------
def poll_detail(request, poll_id):

    poll = get_object_or_404(Poll, id=poll_id)
    choices = poll.choice_set.all()

    voted = False

    if request.user.is_authenticated:
        voted = Vote.objects.filter(poll=poll, user=request.user).exists()

    # Prepare chart data: counts per choice (preserve order of choices)
    votes_qs = Vote.objects.filter(poll=poll).values("choice_id").annotate(count=Count("id"))
    counts_map = {v["choice_id"]: v["count"] for v in votes_qs}
    labels = [c.choice_text for c in choices]
    data = [counts_map.get(c.id, 0) for c in choices]

    return render(request, "polls/poll_detail.html", {
        "poll": poll,
        "choices": choices,
        "voted": voted,
        "chart_labels": json.dumps(labels),
        "chart_data": json.dumps(data),
    })


# -------------------------
# VOTE SYSTEM
# -------------------------
@login_required
def vote(request, poll_id):

    poll = get_object_or_404(Poll, id=poll_id)

    if Vote.objects.filter(poll=poll, user=request.user).exists():
        messages.error(request, "You have already voted!")
        return redirect("polls:poll_detail", poll_id=poll.id)

    if request.method == "POST":
        choice_id = request.POST.get("choice")

        choice = get_object_or_404(Choice, id=choice_id)

        Vote.objects.create(
            poll=poll,
            choice=choice,
            user=request.user
        )

        messages.success(request, "Vote submitted successfully!")

    return redirect("polls:poll_detail", poll_id=poll.id)