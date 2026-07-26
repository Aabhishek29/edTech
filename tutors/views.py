from rest_framework import viewsets

from .models import Tutor
from .serializers import TutorSerializer


class TutorViewSet(viewsets.ModelViewSet):
    queryset = Tutor.objects.prefetch_related('courses').select_related('subject').all()
    serializer_class = TutorSerializer
