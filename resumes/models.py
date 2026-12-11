from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.db import models


class Resume(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='resumes',
    )
    file = models.FileField(
        upload_to='resumes/%Y/%m/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    original_name = models.CharField(max_length=255, blank=True)
    extracted_text = models.TextField(blank=True)
    extracted_skills = models.TextField(
        blank=True,
        help_text='Comma-separated skills found in the resume.',
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f'{self.user.username} - {self.original_name or self.file.name}'

    @property
    def skill_list(self):
        return [
            skill.strip()
            for skill in self.extracted_skills.split(',')
            if skill.strip()
        ]