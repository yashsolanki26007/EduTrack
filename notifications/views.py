from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

from students.models import Student
from .models import Notification
from accounts.decorators import role_required


@role_required('Admin', 'Teacher')
def notification_list(request):
    notifications = Notification.objects.select_related(
        'student'
    ).all().order_by('-created_at')

    search = request.GET.get('search', '').strip()

    if search:
        notifications = notifications.filter(
            Q(title__icontains=search) |
            Q(message__icontains=search) |
            Q(student__first_name__icontains=search) |
            Q(student__last_name__icontains=search)
        )

    return render(request, 'notifications/notification_list.html', {
        'notifications': notifications,
    })


@role_required('Admin', 'Teacher')
def add_notification(request):
    students = Student.objects.filter(status='Active')

    if request.method == 'POST':
        student = get_object_or_404(
            Student,
            id=request.POST.get('student'),
            status='Active'
        )

        title = request.POST.get('title', '').strip()
        message = request.POST.get('message', '').strip()
        notification_type = request.POST.get('notification_type')

        if not title or not message:
            messages.error(request, 'Title and message are required.')
            return redirect('add_notification')

        notification = Notification.objects.create(
            student=student,
            title=title,
            message=message,
            notification_type=notification_type,
        )

        if student.email:
            try:
                send_mail(
                    subject=f'EduTrack: {title}',
                    message=(
                        f'Hello {student.first_name},\n\n'
                        f'{message}\n\n'
                        f'Regards,\nEduTrack Administration'
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[student.email],
                    fail_silently=False,
                )

                messages.success(
                    request,
                    'Notification saved and email generated successfully.'
                )

            except Exception:
                messages.warning(
                    request,
                    'Notification saved, but email could not be sent.'
                )
        else:
            messages.warning(
                request,
                'Notification saved, but the student has no email address.'
            )

        return redirect('notification_list')

    return render(request, 'notifications/add_notification.html', {
        'students': students,
    })


@role_required('Admin', 'Teacher')
def mark_as_read(request, notification_id):
    notification = get_object_or_404(
        Notification,
        id=notification_id
    )

    if request.method == 'POST':
        notification.is_read = True
        notification.save()

    return redirect('notification_list')


@role_required('Admin', 'Teacher')
def delete_notification(request, notification_id):
    notification = get_object_or_404(
        Notification,
        id=notification_id
    )

    if request.method == 'POST':
        notification.delete()

    return redirect('notification_list')
