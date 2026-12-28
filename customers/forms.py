from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "age", "course", "email"]
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name", "maxlength": 100}),
            "age": forms.NumberInput(attrs={"min": 1, "max": 120}),
            "course": forms.TextInput(attrs={"maxlength": 100}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
        }

    def clean_name(self):
        name = " ".join(self.cleaned_data["name"].split())
        if not name:
            raise forms.ValidationError("Enter the student's name.")
        return name

    def clean_course(self):
        course = " ".join(self.cleaned_data["course"].split())
        if not course:
            raise forms.ValidationError("Enter a course name.")
        return course


class RegistrationForm(UserCreationForm):
    """Public registration deliberately has no role selection."""

    email = forms.EmailField(max_length=254, widget=forms.EmailInput(attrs={"autocomplete": "email"}))

    def clean_email(self):
        email = self.cleaned_data["email"].strip()
        if self._meta.model.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email address already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            self.save_m2m()
        return user


class StudentSearchForm(forms.Form):
    search = forms.CharField(required=False, max_length=100, strip=True)
