from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAdminUser

from .models import Enquiry
from .serializers import EnquirySerializer


class EnquiryViewSet(viewsets.ModelViewSet):
    """Public admission enquiry form. Anyone can submit (create); only staff can view or manage leads."""

    queryset = Enquiry.objects.all()
    serializer_class = EnquirySerializer

    def get_permissions(self):
        if self.action == 'create':
            return [AllowAny()]
        return [IsAdminUser()]
