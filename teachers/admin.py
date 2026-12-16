from django.contrib import admin
from django.contrib import admin
from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):

    list_display = (
        'teacher_id',
        'first_name',
        'last_name',
        'subject',
        'email',
        'phone',
        'status',
    )

    list_filter = ('subject', 'status', 'gender')

    search_fields = (
        'teacher_id',
        'first_name',
        'last_name',
        'email',
    )

    ordering = ('teacher_id',)
# Register your models here.
