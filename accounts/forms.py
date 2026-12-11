from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import StudentProfile


User = get_user_model()


class StudentRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = (
            'username',
            'email',
            'first_name',
            'last_name',
            'password1',
            'password2',
        )

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'An account with this email already exists.'
            )

        return email

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        placeholders = {
            'username': 'Choose a username',
            'email': 'Enter your email address',
            'first_name': 'First name',
            'last_name': 'Last name',
            'password1': 'Create a password',
            'password2': 'Confirm your password',
        }

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = placeholders.get(field_name, '')


class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = (
            'college',
            'degree',
            'graduation_year',
            'skills',
            'projects',
            'experience',
            'bio',
            'linkedin_url',
            'github_url',
            'portfolio_url',
        )
        widgets = {
            'skills': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Python, Django, SQL, HTML, CSS',
            }),
            'projects': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Describe your important projects',
            }),
            'experience': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Internships, freelance work, or other experience',
            }),
            'bio': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Write a short introduction about yourself',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'