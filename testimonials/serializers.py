from rest_framework import serializers

from .models import ExamResult, GoogleReview, Testimonial, Topper


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = ['id', 'role', 'name', 'photo', 'course', 'message', 'rating', 'created_at']


class TopperSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topper
        fields = ['id', 'name', 'photo', 'exam', 'score_or_rank', 'year', 'course']


class ExamResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamResult
        fields = ['id', 'exam_name', 'year', 'description', 'result_image', 'course']


class GoogleReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = GoogleReview
        fields = ['id', 'reviewer_name', 'rating', 'review_text', 'review_date']
