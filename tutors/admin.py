from django.contrib import admin

from .models import Tutor


@admin.register(Tutor)
class TutorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'subject', 'experience_years', 'teaching_mode', 'demo_class_available']
    list_filter = ['teaching_mode', 'subject', 'demo_class_available']
    search_fields = ['full_name', 'exam_specialization']
    filter_horizontal = ['courses']
