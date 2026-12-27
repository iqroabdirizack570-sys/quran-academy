from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import MemorizationProgress


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=150, required=True, label="Full name")
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "first_name", "email", "password1", "password2")


class MemorizationProgressForm(forms.ModelForm):
    class Meta:
        model = MemorizationProgress
        fields = ("surah", "from_ayah", "to_ayah", "notes")
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Optional notes"}),
        }

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get("from_ayah")
        end = cleaned.get("to_ayah")
        if start and end and end < start:
            self.add_error("to_ayah", "The ending ayah must be greater than or equal to the starting ayah.")
        return cleaned
