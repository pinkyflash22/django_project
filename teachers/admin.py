from django.contrib import admin

from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'department']
    search_fields = ['name', 'email', 'subject', 'department']
