from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from internships.models import Internship

from .forms import ResumeUploadForm
from .services import extract_skills, extract_text_from_pdf


@login_required
def resume_analysis(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)

        if form.is_valid():
            uploaded_file = form.cleaned_data['file']

            try:
                extracted_text = extract_text_from_pdf(uploaded_file)
            except Exception:
                messages.error(
                    request,
                    'We could not read this PDF. Please upload a valid '
                    'text-based PDF resume.',
                )
                return redirect('resumes:analysis')

            uploaded_file.seek(0)
            resume = form.save(commit=False)
            resume.user = request.user
            resume.original_name = uploaded_file.name
            resume.extracted_text = extracted_text
            resume.extracted_skills = ', '.join(
                extract_skills(extracted_text)
            )
            resume.save()

            if extracted_text:
                messages.success(
                    request,
                    'Resume uploaded and analysed successfully.',
                )
            else:
                messages.warning(
                    request,
                    'Resume uploaded, but no readable text was found. '
                    'Scanned image PDFs cannot be analysed yet.',
                )

            return redirect('resumes:analysis')
    else:
        form = ResumeUploadForm()

    latest_resume = request.user.resumes.first()
    matches = []

    if latest_resume and latest_resume.skill_list:
        resume_skills = {
            skill.lower() for skill in latest_resume.skill_list
        }

        for internship in Internship.objects.filter(is_active=True):
            required_skills = internship.skill_list
            if not required_skills:
                continue

            matched_skills = [
                skill
                for skill in required_skills
                if skill.lower() in resume_skills
            ]
            missing_skills = [
                skill
                for skill in required_skills
                if skill.lower() not in resume_skills
            ]
            score = round(
                len(matched_skills) / len(required_skills) * 100
            )

            matches.append(
                {
                    'internship': internship,
                    'score': score,
                    'matched_skills': matched_skills,
                    'missing_skills': missing_skills,
                }
            )

        matches.sort(key=lambda item: item['score'], reverse=True)

    context = {
        'form': form,
        'latest_resume': latest_resume,
        'matches': matches,
    }
    return render(request, 'resumes/resume_analysis.html', context)