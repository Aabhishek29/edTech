from rest_framework import viewsets

from .models import ExamResult, GoogleReview, Testimonial, Topper
from .serializers import (
    ExamResultSerializer,
    GoogleReviewSerializer,
    TestimonialSerializer,
    TopperSerializer,
)


class TestimonialViewSet(viewsets.ModelViewSet):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer


class TopperViewSet(viewsets.ModelViewSet):
    queryset = Topper.objects.all()
    serializer_class = TopperSerializer


class ExamResultViewSet(viewsets.ModelViewSet):
    queryset = ExamResult.objects.all()
    serializer_class = ExamResultSerializer


class GoogleReviewViewSet(viewsets.ModelViewSet):
    queryset = GoogleReview.objects.all()
    serializer_class = GoogleReviewSerializer
