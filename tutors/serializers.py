from rest_framework import serializers

from courses.models import Course, Subject
from .models import Tutor


class TutorSerializer(serializers.ModelSerializer):
    subject = serializers.PrimaryKeyRelatedField(queryset=Subject.objects.all(), allow_null=True, required=False)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    courses = serializers.PrimaryKeyRelatedField(queryset=Course.objects.all(), many=True, required=False)

    class Meta:
        model = Tutor
        fields = [
            'id', 'full_name', 'photo', 'subject', 'subject_name', 'qualification',
            'experience_years', 'classes_taught', 'courses', 'exam_specialization',
            'teaching_mode', 'available_days', 'available_time', 'location',
            'short_bio', 'achievements', 'languages_spoken', 'demo_class_available',
            'created_at', 'updated_at',
        ]
