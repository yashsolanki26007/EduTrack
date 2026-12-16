from django.shortcuts import render, redirect, get_object_or_404
from students.models import Student
from .models import Parent
from accounts.decorators import role_required


@role_required('Admin', 'Teacher')
def parent_list(request):
    parents = Parent.objects.select_related('student').all().order_by('-id')

    search = request.GET.get('search', '').strip()

    if search:
        from django.db.models import Q
        parents = parents.filter(
            Q(name__icontains=search) |
            Q(student__first_name__icontains=search) |
            Q(student__last_name__icontains=search)
        )

    return render(request, 'parents/parent_list.html', {
        'parents': parents,
    })


@role_required('Admin')
def add_parent(request):
    students = Student.objects.filter(status='Active')

    if request.method == 'POST':
        Parent.objects.create(
            student_id=request.POST.get('student'),
            name=request.POST.get('name'),
            relationship=request.POST.get('relationship'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
        )
        return redirect('parent_list')

    return render(request, 'parents/add_parent.html', {
        'students': students,
    })


@role_required('Admin')
def edit_parent(request, parent_id):
    parent = get_object_or_404(Parent, id=parent_id)
    students = Student.objects.filter(status='Active')

    if request.method == 'POST':
        parent.student_id = request.POST.get('student')
        parent.name = request.POST.get('name')
        parent.relationship = request.POST.get('relationship')
        parent.email = request.POST.get('email')
        parent.phone = request.POST.get('phone')
        parent.address = request.POST.get('address')
        parent.save()

        return redirect('parent_list')

    return render(request, 'parents/edit_parent.html', {
        'parent': parent,
        'students': students,
    })


@role_required('Admin')
def delete_parent(request, parent_id):
    parent = get_object_or_404(Parent, id=parent_id)

    if request.method == 'POST':
        parent.delete()

    return redirect('parent_list')
