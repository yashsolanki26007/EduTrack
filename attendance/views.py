from django.shortcuts import render, redirect
from django.utils import timezone
from django.db import transaction
from django.core.mail import send_mail
from django.conf import settings

from students.models import Student
from .models import Attendance
from notifications.models import Notification
from accounts.decorators import role_required


@role_required('Admin', 'Teacher')
def attendance_list(request):
    selected_date = request.GET.get(
        'date',
        timezone.localdate().isoformat()
    )

    records = Attendance.objects.filter(
        date=selected_date
    ).select_related('student')

    return render(request, 'attendance/attendance_list.html', {
        'records': records,
        'selected_date': selected_date,
    })


@role_required('Admin', 'Teacher')
def mark_attendance(request):
    students = Student.objects.filter(
        status='Active'
    ).order_by('student_id')

    selected_date = request.GET.get(
        'date',
        timezone.localdate().isoformat()
    )

    if request.method == 'POST':
        selected_date = request.POST.get('date')

        alerts_to_send = []

        with transaction.atomic():

            existing_records = Attendance.objects.filter(
                date=selected_date
            ).values_list('student_id', 'status')

            previous_attendance = dict(existing_records)

            for student in students:
                status = request.POST.get(f'status_{student.id}')

                if status in ['Present', 'Absent', 'Late']:

                    Attendance.objects.update_or_create(
                        student=student,
                        date=selected_date,
                        defaults={'status': status}
                    )

                    previous_status = previous_attendance.get(student.id)

                    if status == 'Absent' and previous_status != 'Absent':

                        notification = Notification.objects.create(
                            student=student,
                            title='Attendance Absence Alert',
                            message=(
                                f'You were marked absent on {selected_date}. '
                                'Please contact your teacher if this is incorrect.'
                            ),
                            notification_type='Attendance'
                        )

                        alerts_to_send.append((student, notification))

        # Send emails after attendance transaction is committed
        for student, notification in alerts_to_send:

            if student.email:
                try:
                    send_mail(
                        subject=notification.title,
                        message=(
                            f'Hello {student.first_name},\n\n'
                            f'{notification.message}\n\n'
                            'Regards,\nEduTrack Administration'
                        ),
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[student.email],
                        fail_silently=False,
                    )
                except Exception:
                    pass

        return redirect(f'/attendance/?date={selected_date}')

    existing_records = Attendance.objects.filter(
        date=selected_date
    ).values_list('student_id', 'status')

    attendance_data = dict(existing_records)

    for student in students:
        student.current_attendance = attendance_data.get(
            student.id, 'Present'
        )

    return render(request, 'attendance/mark_attendance.html', {
        'students': students,
        'selected_date': selected_date,
    })
