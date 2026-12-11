from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import StudentProfileForm, StudentRegistrationForm
from .models import StudentProfile


def register(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            StudentProfile.objects.create(user=user)
            login(request, user)
            messages.success(
                request,
                "Your InternTrack account has been created. Complete your profile to get started.",
            )
            return redirect("accounts:profile_edit")
    else:
        form = StudentRegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "Welcome back to InternTrack.")
            return redirect("accounts:dashboard")
    else:
        form = AuthenticationForm(request)

    for field in form.fields.values():
        field.widget.attrs["class"] = "form-control"

    return render(request, "accounts/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("home")


@login_required
def dashboard(request):
    profile, _created = StudentProfile.objects.get_or_create(user=request.user)

    profile_fields = [
        profile.college,
        profile.degree,
        profile.graduation_year,
        profile.skills,
        profile.projects,
        profile.bio,
    ]
    completed_fields = sum(1 for value in profile_fields if value)
    profile_completion = round((completed_fields / len(profile_fields)) * 100)

    applications = request.user.applications.select_related("internship")
    status_model = applications.model

    status_counts = [
        {
            "value": value,
            "label": label,
            "count": applications.filter(status=value).count(),
        }
        for value, label in status_model.Status.choices
    ]

    upcoming_deadlines = (
        request.user.saved_internships.select_related("internship")
        .filter(internship__deadline__gte=timezone.localdate())
        .order_by("internship__deadline")[:5]
    )

    context = {
        "profile": profile,
        "profile_completion": profile_completion,
        "total_applications": applications.count(),
        "saved_count": request.user.saved_internships.count(),
        "status_counts": status_counts,
        "recent_applications": applications[:5],
        "upcoming_deadlines": upcoming_deadlines,
    }
    return render(request, "accounts/dashboard.html", context)


@login_required
def profile_edit(request):
    profile, _created = StudentProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = StudentProfileForm(request.POST, instance=profile)

        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("accounts:dashboard")
    else:
        form = StudentProfileForm(instance=profile)

    return render(
        request,
        "accounts/profile_form.html",
        {"form": form, "profile": profile},
    )
