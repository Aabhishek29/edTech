from rest_framework import serializers

from .models import Enquiry


class EnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = Enquiry
        fields = [
            'id', 'name', 'phone', 'email', 'course_interested', 'message',
            'status', 'created_at',
        ]
        read_only_fields = ['status', 'created_at']
