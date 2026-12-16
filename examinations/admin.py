from django.contrib import admin
from .models import Examination, Result


@admin.register(Examination)
class ExaminationAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'exam_type',
        'academic_year',
        'start_date',
        'end_date',
    )

    list_filter = ('exam_type', 'academic_year')
    search_fields = ('name', 'academic_year')


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'examination',
        'subject',
        'total_marks',
        'obtained_marks',
    )

    list_filter = ('examination', 'subject')
    search_fields = (
        'student__first_name',
        'student__last_name',
        'subject',
    )