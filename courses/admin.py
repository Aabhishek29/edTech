from django.contrib import admin

from .models import Course, Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    search_fields = ['name']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'class_or_exam_level', 'mode', 'admission_status', 'fees', 'start_date']
    list_filter = ['mode', 'admission_status', 'subjects']
    search_fields = ['name', 'class_or_exam_level']
    filter_horizontal = ['subjects']
