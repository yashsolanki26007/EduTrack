from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'student_id',
        'first_name',
        'last_name',
        'course',
        'semester',
        'phone',
        'status',
    )

    list_filter = ('course', 'semester', 'status', 'gender')

    search_fields = (
        'student_id',
        'first_name',
        'last_name',
        'email',
        'phone',
    )

    ordering = ('student_id',)