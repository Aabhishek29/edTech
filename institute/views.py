from rest_framework import viewsets

from .models import Institute
from .serializers import InstituteSerializer


class InstituteViewSet(viewsets.ModelViewSet):
    queryset = Institute.objects.prefetch_related('social_links', 'brand_assets').all()
    serializer_class = InstituteSerializer
