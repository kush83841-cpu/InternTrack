from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from internships.models import Internship

from .forms import ApplicationUpdateForm
from .models import Application, SavedInternship


@login_required
def my_applications(request):
    applications = (
        Application.objects.filter(user=request.user)
        .select_related('internship')
    )
    saved_internships = (
        SavedInternship.objects.filter(user=request.user)
        .select_related('internship')
    )

    selected_status = request.GET.get('status', '').strip()
    if selected_status in Application.Status.values:
        applications = applications.filter(status=selected_status)

    context = {
        'applications': applications,
        'saved_internships': saved_internships,
        'selected_status': selected_status,
        'status_choices': Application.Status.choices,
    }
    return render(request, 'applications/my_applications.html', context)


@login_required
@require_POST
def toggle_save(request, internship_id):
    internship = get_object_or_404(
        Internship,
        pk=internship_id,
        is_active=True,
    )
    saved = SavedInternship.objects.filter(
        user=request.user,
        internship=internship,
    ).first()

    if saved:
        saved.delete()
        messages.success(request, 'Internship removed from your saved list.')
    else:
        SavedInternship.objects.create(
            user=request.user,
            internship=internship,
        )
        messages.success(request, 'Internship saved.')

    return redirect('internships:detail', pk=internship.pk)


@login_required
@require_POST
def start_tracking(request, internship_id):
    internship = get_object_or_404(
        Internship,
        pk=internship_id,
        is_active=True,
    )
    application, created = Application.objects.get_or_create(
        user=request.user,
        internship=internship,
    )

    if created:
        messages.success(
            request,
            'Application added to your tracker as Applied.',
        )
    else:
        messages.info(
            request,
            'You are already tracking this application.',
        )

    return redirect('applications:my_applications')


@login_required
def update_application(request, pk):
    application = get_object_or_404(
        Application,
        pk=pk,
        user=request.user,
    )

    if request.method == 'POST':
        form = ApplicationUpdateForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application updated.')
            return redirect('applications:my_applications')
    else:
        form = ApplicationUpdateForm(instance=application)

    return render(
        request,
        'applications/application_form.html',
        {'form': form, 'application': application},
    )


@login_required
@require_POST
def delete_application(request, pk):
    application = get_object_or_404(
        Application,
        pk=pk,
        user=request.user,
    )
    application.delete()
    messages.success(request, 'Application removed from your tracker.')
    return redirect('applications:my_applications')