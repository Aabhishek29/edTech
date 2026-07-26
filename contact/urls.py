from rest_framework.routers import DefaultRouter

from .views import EnquiryViewSet

router = DefaultRouter()
router.register('enquiries', EnquiryViewSet)

urlpatterns = router.urls
