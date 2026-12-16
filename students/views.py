from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from accounts.decorators import role_required


@role_required('Admin', 'Teacher')
def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            student_id=request.POST.get('student_id'),
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            date_of_birth=request.POST.get('date_of_birth'),
            gender=request.POST.get('gender'),
            course=request.POST.get('course'),
            semester=request.POST.get('semester'),
            guardian_name=request.POST.get('guardian_name'),
            guardian_phone=request.POST.get('guardian_phone'),
            address=request.POST.get('address'),
            admission_date=request.POST.get('admission_date'),
            status=request.POST.get('status'),
        )
        return redirect('student_list')

    return render(request, 'students/add_student.html')


@role_required('Admin', 'Teacher')
def student_list(request):
    students = Student.objects.all()

    return render(request, 'students/student_list.html', {
        'students': students,
    })


@role_required('Admin', 'Teacher')
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()

    return redirect('student_list')


@role_required('Admin', 'Teacher')
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.student_id = request.POST.get('student_id')
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.gender = request.POST.get('gender')
        student.course = request.POST.get('course')
        student.semester = request.POST.get('semester')
        student.guardian_name = request.POST.get('guardian_name')
        student.guardian_phone = request.POST.get('guardian_phone')
        student.address = request.POST.get('address')
        student.admission_date = request.POST.get('admission_date')
        student.status = request.POST.get('status')

        student.save()
        return redirect('student_list')

    return render(request, 'students/edit_student.html', {
        'student': student
    })
