from django import forms
from .models import Poll, Choice, Category


class PollForm(forms.ModelForm):
    class Meta:
        model = Poll
        fields = [
            "title",
            "question",
            "description",
            "category",
            "start_date",
            "end_date",
            "status",
            "visibility",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "question": forms.Textarea(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-select"}),
            "start_date": forms.DateTimeInput(attrs={"type": "datetime-local", "class": "form-control"}),
            "end_date": forms.DateTimeInput(attrs={"type": "datetime-local", "class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "visibility": forms.Select(attrs={"class": "form-select"}),
        }


class ChoiceForm(forms.ModelForm):
    class Meta:
        model = Choice
        fields = ["choice_text"]
        widgets = {
            "choice_text": forms.TextInput(attrs={"class": "form-control"})
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }