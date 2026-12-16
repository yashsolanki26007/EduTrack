from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Sum
from django.utils import timezone

from students.models import Student
from teachers.models import Teacher
from attendance.models import Attendance
from fees.models import Fee
from parents.models import Parent
from examinations.models import Examination
from notifications.models import Notification


@login_required
def home(request):

    if not request.user.is_superuser:
        if not hasattr(request.user, 'profile'):
            return HttpResponseForbidden('User profile not found.')

        role = request.user.profile.role

        if role == 'Teacher':
            return redirect('teacher_dashboard')

        elif role == 'Student':
            return redirect('student_dashboard')

        elif role != 'Admin':
            return HttpResponseForbidden('Access denied.')

    today = timezone.localdate()

    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_parents = Parent.objects.count()
    total_examinations = Examination.objects.count()
    total_notifications = Notification.objects.count()

    today_attendance = Attendance.objects.filter(date=today)

    present_count = today_attendance.filter(status='Present').count()
    absent_count = today_attendance.filter(status='Absent').count()

    attendance_percentage = 0

    if today_attendance.exists():
        attendance_percentage = round(
            (present_count / today_attendance.count()) * 100, 2
        )

    fee_data = Fee.objects.aggregate(
        total=Sum('total_amount'),
        paid=Sum('paid_amount')
    )

    total_fees = fee_data['total'] or 0
    paid_fees = fee_data['paid'] or 0
    pending_fees = total_fees - paid_fees

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_parents': total_parents,
        'total_examinations': total_examinations,
        'total_notifications': total_notifications,
        'present_count': present_count,
        'absent_count': absent_count,
        'attendance_percentage': attendance_percentage,
        'total_fees': total_fees,
        'paid_fees': paid_fees,
        'pending_fees': pending_fees,
    }

    return render(request, 'dashboard/index.html', context)
