from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from students.models import Student
from .models import Examination, Result
from accounts.decorators import role_required


@role_required('Admin', 'Teacher')
def exam_list(request):
    examinations = Examination.objects.all().order_by('-start_date')

    return render(request, 'examinations/exam_list.html', {
        'examinations': examinations,
    })


@role_required('Admin')
def add_exam(request):
    if request.method == 'POST':
        Examination.objects.create(
            name=request.POST.get('name'),
            exam_type=request.POST.get('exam_type'),
            academic_year=request.POST.get('academic_year'),
            start_date=request.POST.get('start_date'),
            end_date=request.POST.get('end_date'),
        )

        return redirect('exam_list')

    return render(request, 'examinations/add_exam.html')


@role_required('Admin', 'Teacher')
def result_list(request):
    results = Result.objects.select_related(
        'student', 'examination'
    ).all().order_by('-id')

    search = request.GET.get('search', '').strip()

    if search:
        results = results.filter(
            Q(student__first_name__icontains=search) |
            Q(student__last_name__icontains=search) |
            Q(student__student_id__icontains=search) |
            Q(subject__icontains=search)
        )

    return render(request, 'examinations/result_list.html', {
        'results': results,
    })


@role_required('Admin', 'Teacher')
def add_result(request):
    students = Student.objects.filter(status='Active')
    examinations = Examination.objects.all()

    if request.method == 'POST':
        Result.objects.create(
            examination_id=request.POST.get('examination'),
            student_id=request.POST.get('student'),
            subject=request.POST.get('subject'),
            total_marks=request.POST.get('total_marks'),
            obtained_marks=request.POST.get('obtained_marks'),
        )

        return redirect('result_list')

    return render(request, 'examinations/add_result.html', {
        'students': students,
        'examinations': examinations,
    })


@role_required('Admin')
def delete_result(request, result_id):
    result = get_object_or_404(Result, id=result_id)

    if request.method == 'POST':
        result.delete()

    return redirect('result_list')
