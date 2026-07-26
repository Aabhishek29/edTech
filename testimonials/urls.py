from rest_framework.routers import DefaultRouter

from .views import ExamResultViewSet, GoogleReviewViewSet, TestimonialViewSet, TopperViewSet

router = DefaultRouter()
router.register('testimonials', TestimonialViewSet)
router.register('toppers', TopperViewSet)
router.register('exam-results', ExamResultViewSet)
router.register('google-reviews', GoogleReviewViewSet)

urlpatterns = router.urls
