from django.contrib import admin
from .models import Parent


@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'student',
        'relationship',
        'email',
        'phone',
    )

    list_filter = ('relationship',)

    search_fields = (
        'name',
        'student__first_name',
        'student__last_name',
        'phone',
    )