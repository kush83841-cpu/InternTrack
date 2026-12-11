from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Internship


def internship_list(request):
    internships = Internship.objects.filter(is_active=True)

    search_query = request.GET.get("q", "").strip()
    work_mode = request.GET.get("work_mode", "").strip()

    if search_query:
        internships = internships.filter(
            Q(title__icontains=search_query)
            | Q(company__icontains=search_query)
            | Q(location__icontains=search_query)
            | Q(skills_required__icontains=search_query)
        )

    if work_mode in Internship.WorkMode.values:
        internships = internships.filter(work_mode=work_mode)

    profile_skills = set()
    if request.user.is_authenticated:
        profile = getattr(request.user, "profile", None)
        if profile:
            profile_skills = {skill.lower() for skill in profile.skill_list}

    internship_list = list(internships)

    for internship in internship_list:
        required_skills = internship.skill_list
        matched_skills = [
            skill for skill in required_skills if skill.lower() in profile_skills
        ]
        missing_skills = [
            skill for skill in required_skills if skill.lower() not in profile_skills
        ]

        if required_skills and profile_skills:
            internship.match_score = round(
                (len(matched_skills) / len(required_skills)) * 100
            )
        else:
            internship.match_score = None

        internship.matched_skills = matched_skills
        internship.missing_skills = missing_skills

    if profile_skills:
        internship_list.sort(
            key=lambda internship: (
                -(internship.match_score or 0),
                internship.deadline is None,
                internship.deadline,
            )
        )

    context = {
        "internships": internship_list,
        "search_query": search_query,
        "selected_work_mode": work_mode,
        "work_modes": Internship.WorkMode.choices,
        "has_profile_skills": bool(profile_skills),
    }
    return render(request, "internships/internship_list.html", context)


def internship_detail(request, pk):
    internship = get_object_or_404(
        Internship,
        pk=pk,
        is_active=True,
    )

    is_saved = False
    tracked_application = None

    if request.user.is_authenticated:
        is_saved = request.user.saved_internships.filter(
            internship=internship,
        ).exists()
        tracked_application = request.user.applications.filter(
            internship=internship,
        ).first()

    context = {
        "internship": internship,
        "is_saved": is_saved,
        "tracked_application": tracked_application,
    }
    return render(
        request,
        "internships/internship_detail.html",
        context,
    )
