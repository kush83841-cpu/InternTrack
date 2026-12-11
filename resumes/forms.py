from django import forms

from .models import Resume


class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['file']
        widgets = {
            'file': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control',
                    'accept': 'application/pdf,.pdf',
                }
            ),
        }
        labels = {
            'file': 'Resume PDF',
        }
        help_texts = {
            'file': 'Upload a PDF resume (maximum 5 MB).',
        }

    def clean_file(self):
        uploaded_file = self.cleaned_data['file']

        if not uploaded_file.name.lower().endswith('.pdf'):
            raise forms.ValidationError('Please upload a PDF file.')

        max_size = 5 * 1024 * 1024
        if uploaded_file.size > max_size:
            raise forms.ValidationError(
                'This file is too large. Please upload a PDF under 5 MB.'
            )

        return uploaded_file