from django.db import models
from django.utils import timezone


class Internship(models.Model):
    class WorkMode(models.TextChoices):
        REMOTE = "remote", "Remote"
        HYBRID = "hybrid", "Hybrid"
        ONSITE = "onsite", "On-site"

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    work_mode = models.CharField(
        max_length=20,
        choices=WorkMode.choices,
        default=WorkMode.REMOTE,
    )
    stipend = models.CharField(max_length=100, blank=True)
    duration = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    skills_required = models.TextField(
        blank=True,
        help_text="Comma-separated skills, for example: Python, Django, SQL",
    )
    eligibility = models.TextField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    application_url = models.URLField(blank=True)
    source_name = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["deadline", "-created_at"]

    def __str__(self):
        return f"{self.title} at {self.company}"

    @property
    def skill_list(self):
        return [
            skill.strip() for skill in self.skills_required.split(",") if skill.strip()
        ]

    @property
    def is_deadline_passed(self):
        return bool(self.deadline and self.deadline < timezone.localdate())
