from django.contrib import admin

from .models import ExamResult, GoogleReview, Testimonial, Topper


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'course', 'rating', 'created_at']
    list_filter = ['role', 'rating', 'course']
    search_fields = ['name', 'message']


@admin.register(Topper)
class TopperAdmin(admin.ModelAdmin):
    list_display = ['name', 'exam', 'score_or_rank', 'year', 'course']
    list_filter = ['exam', 'year']
    search_fields = ['name']


@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    list_display = ['exam_name', 'year', 'course']
    list_filter = ['year']


@admin.register(GoogleReview)
class GoogleReviewAdmin(admin.ModelAdmin):
    list_display = ['reviewer_name', 'rating', 'review_date']
    list_filter = ['rating']
