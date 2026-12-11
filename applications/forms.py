from django import forms

from .models import Application


class ApplicationUpdateForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['status', 'applied_on', 'notes']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'applied_on': forms.DateInput(
                attrs={'class': 'form-control', 'type': 'date'},
                format='%Y-%m-%d',
            ),
            'notes': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': (
                        'Interview date, HR name, follow-up reminder...'
                    ),
                }
            ),
        }
        labels = {
            'status': 'Application status',
            'applied_on': 'Applied on',
            'notes': 'Notes',
        }