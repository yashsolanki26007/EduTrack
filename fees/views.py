from django.shortcuts import render, redirect, get_object_or_404
from students.models import Student
from django.db.models import Q, Sum
from .models import Fee
from accounts.decorators import role_required


@role_required('Admin', 'Teacher')
def fee_list(request):
    fees = Fee.objects.select_related('student').all().order_by('-id')

    search = request.GET.get('search', '').strip()
    status = request.GET.get('status', '').strip()

    if search:
        fees = fees.filter(
            Q(student__first_name__icontains=search) |
            Q(student__last_name__icontains=search) |
            Q(student__student_id__icontains=search) |
            Q(transaction_id__icontains=search)
        )

    if status:
        fees = fees.filter(status=status)

    total_fees = Fee.objects.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    total_paid = Fee.objects.aggregate(
        total=Sum('paid_amount')
    )['total'] or 0

    total_pending = total_fees - total_paid

    return render(request, 'fees/fee_list.html', {
        'fees': fees,
        'total_fees': total_fees,
        'total_paid': total_paid,
        'total_pending': total_pending,
    })


@role_required('Admin')
def add_fee(request):
    students = Student.objects.filter(status='Active').order_by('student_id')

    if request.method == 'POST':
        Fee.objects.create(
            student_id=request.POST.get('student'),
            total_amount=request.POST.get('total_amount'),
            paid_amount=request.POST.get('paid_amount'),
            due_date=request.POST.get('due_date'),
            payment_date=request.POST.get('payment_date') or None,
            status=request.POST.get('status'),
            payment_method=request.POST.get('payment_method'),
            transaction_id=request.POST.get('transaction_id'),
            remarks=request.POST.get('remarks'),
        )
        return redirect('fee_list')

    return render(request, 'fees/add_fee.html', {
        'students': students
    })


@role_required('Admin')
def edit_fee(request, fee_id):
    fee = get_object_or_404(Fee, id=fee_id)
    students = Student.objects.filter(status='Active').order_by('student_id')

    if request.method == 'POST':
        fee.student_id = request.POST.get('student')
        fee.total_amount = request.POST.get('total_amount')
        fee.paid_amount = request.POST.get('paid_amount')
        fee.due_date = request.POST.get('due_date')
        fee.payment_date = request.POST.get('payment_date') or None
        fee.status = request.POST.get('status')
        fee.payment_method = request.POST.get('payment_method')
        fee.transaction_id = request.POST.get('transaction_id')
        fee.remarks = request.POST.get('remarks')

        fee.save()
        return redirect('fee_list')

    return render(request, 'fees/edit_fee.html', {
        'fee': fee,
        'students': students,
    })


@role_required('Admin')
def delete_fee(request, fee_id):
    fee = get_object_or_404(Fee, id=fee_id)

    if request.method == 'POST':
        fee.delete()

    return redirect('fee_list')
