from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Teacher
from accounts.decorators import role_required


@role_required('Admin', 'Teacher')
def teacher_list(request):
    teachers = Teacher.objects.all().order_by('-id')
    search = request.GET.get('search', '').strip()

    if search:
        teachers = teachers.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(teacher_id__icontains=search) |
            Q(subject__icontains=search) |
            Q(email__icontains=search)
        )

    return render(request, 'teachers/teacher_list.html', {
        'teachers': teachers
    })


@role_required('Admin')
def add_teacher(request):
    if request.method == 'POST':
        Teacher.objects.create(
            teacher_id=request.POST.get('teacher_id'),
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            gender=request.POST.get('gender'),
            subject=request.POST.get('subject'),
            qualification=request.POST.get('qualification'),
            experience=request.POST.get('experience'),
            joining_date=request.POST.get('joining_date'),
            address=request.POST.get('address'),
            status=request.POST.get('status'),
        )
        return redirect('teacher_list')

    return render(request, 'teachers/add_teacher.html')


@role_required('Admin')
def edit_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)

    if request.method == 'POST':
        teacher.teacher_id = request.POST.get('teacher_id')
        teacher.first_name = request.POST.get('first_name')
        teacher.last_name = request.POST.get('last_name')
        teacher.email = request.POST.get('email')
        teacher.phone = request.POST.get('phone')
        teacher.gender = request.POST.get('gender')
        teacher.subject = request.POST.get('subject')
        teacher.qualification = request.POST.get('qualification')
        teacher.experience = request.POST.get('experience')
        teacher.joining_date = request.POST.get('joining_date')
        teacher.address = request.POST.get('address')
        teacher.status = request.POST.get('status')

        teacher.save()
        return redirect('teacher_list')

    return render(request, 'teachers/edit_teacher.html', {
        'teacher': teacher
    })


@role_required('Admin')
def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)

    if request.method == 'POST':
        teacher.delete()

    return redirect('teacher_list')
