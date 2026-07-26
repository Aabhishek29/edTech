from rest_framework import serializers

from .models import Course, Subject


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'name']


class CourseSerializer(serializers.ModelSerializer):
    subjects = SubjectSerializer(many=True, read_only=True)
    subject_ids = serializers.PrimaryKeyRelatedField(
        queryset=Subject.objects.all(), source='subjects', many=True, write_only=True, required=False
    )

    class Meta:
        model = Course
        fields = [
            'id', 'name', 'class_or_exam_level', 'subjects', 'subject_ids',
            'duration', 'batch_timing', 'mode', 'fees', 'admission_status',
            'start_date', 'who_can_join', 'description', 'what_students_will_learn',
            'study_material_included', 'test_series_included', 'doubt_classes_included',
            'certificate_included', 'thumbnail', 'created_at', 'updated_at',
        ]
