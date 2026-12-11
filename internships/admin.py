from django.contrib import admin

from .models import Internship


@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "company",
        "work_mode",
        "location",
        "deadline",
        "is_active",
        "created_at",
    )
    list_filter = ("work_mode", "is_active", "source_name")
    search_fields = ("title", "company", "location", "skills_required")
    ordering = ("deadline", "-created_at")
    readonly_fields = ("created_at", "updated_at")
