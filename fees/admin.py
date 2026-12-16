from django.contrib import admin
from .models import Fee


@admin.register(Fee)
class FeeAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'total_amount',
        'paid_amount',
        'due_date',
        'status',
        'payment_method',
    )

    list_filter = ('status', 'payment_method', 'due_date')

    search_fields = (
        'student__first_name',
        'student__last_name',
        'student__student_id',
        'transaction_id',
    )

    ordering = ('-due_date',)