from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Sum

from students.models import Student
from attendance.models import Attendance
from fees.models import Fee
from examinations.models import Result
from notifications.models import Notification


def login_view(request):

    if request.user.is_authenticated:
        return redirect('role_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('role_dashboard')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def role_dashboard(request):

    if request.user.is_superuser:
        return redirect('admin_dashboard')

    if not hasattr(request.user, 'profile'):
        return HttpResponseForbidden('User profile not found.')

    role = request.user.profile.role

    if role == 'Admin':
        return redirect('admin_dashboard')
    elif role == 'Teacher':
        return redirect('teacher_dashboard')
    elif role == 'Student':
        return redirect('student_dashboard')

    return HttpResponseForbidden('Invalid user role.')


@login_required
def admin_dashboard(request):

    if not request.user.is_superuser:
        if not hasattr(request.user, 'profile') or request.user.profile.role != 'Admin':
            return HttpResponseForbidden('Access denied.')

    return render(request, 'accounts/admin_dashboard.html')


@login_required
def teacher_dashboard(request):

    if not hasattr(request.user, 'profile') or request.user.profile.role != 'Teacher':
        return HttpResponseForbidden('Access denied.')

    return render(request, 'accounts/teacher_dashboard.html')


@login_required
def student_dashboard(request):

    if not hasattr(request.user, 'profile') or request.user.profile.role != 'Student':
        return HttpResponseForbidden('Access denied.')

    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return HttpResponseForbidden(
            'Your student record is not linked to this account. Contact the administrator.'
        )

    attendance_records = Attendance.objects.filter(
        student=student
    ).order_by('-date')

    total_attendance = attendance_records.count()
    present_count = attendance_records.filter(status='Present').count()

    attendance_percentage = 0

    if total_attendance > 0:
        attendance_percentage = round(
            (present_count / total_attendance) * 100, 2
        )

    results = Result.objects.filter(
        student=student
    ).select_related('examination').order_by('-created_at')

    fees = Fee.objects.filter(
        student=student
    ).order_by('-created_at')

    fee_totals = fees.aggregate(
        total=Sum('total_amount'),
        paid=Sum('paid_amount')
    )

    total_fees = fee_totals['total'] or 0
    paid_fees = fee_totals['paid'] or 0
    pending_fees = total_fees - paid_fees

    notifications = Notification.objects.filter(
        student=student
    ).order_by('-created_at')[:5]

    context = {
        'student': student,
        'attendance_records': attendance_records[:5],
        'total_attendance': total_attendance,
        'present_count': present_count,
        'attendance_percentage': attendance_percentage,
        'results': results[:5],
        'fees': fees[:5],
        'total_fees': total_fees,
        'paid_fees': paid_fees,
        'pending_fees': pending_fees,
        'notifications': notifications,
    }

    return render(request, 'accounts/student_dashboard.html', context)

def get_logged_in_student(request):
    if not hasattr(request.user, 'profile'):
        return None

    if request.user.profile.role != 'Student':
        return None

    try:
        return Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return None


@login_required
def my_attendance(request):
    student = get_logged_in_student(request)

    if student is None:
        return HttpResponseForbidden('Student access only.')

    records = Attendance.objects.filter(
        student=student
    ).order_by('-date')

    return render(request, 'accounts/my_attendance.html', {
        'student': student,
        'records': records,
    })


@login_required
def my_results(request):
    student = get_logged_in_student(request)

    if student is None:
        return HttpResponseForbidden('Student access only.')

    results = Result.objects.filter(
        student=student
    ).select_related('examination').order_by('-created_at')

    return render(request, 'accounts/my_results.html', {
        'student': student,
        'results': results,
    })


@login_required
def my_fees(request):
    student = get_logged_in_student(request)

    if student is None:
        return HttpResponseForbidden('Student access only.')

    fees = Fee.objects.filter(
        student=student
    ).order_by('-created_at')

    return render(request, 'accounts/my_fees.html', {
        'student': student,
        'fees': fees,
    })


@login_required
def my_notifications(request):
    student = get_logged_in_student(request)

    if student is None:
        return HttpResponseForbidden('Student access only.')

    notifications = Notification.objects.filter(
        student=student
    ).order_by('-created_at')

    return render(request, 'accounts/my_notifications.html', {
        'student': student,
        'notifications': notifications,
    })