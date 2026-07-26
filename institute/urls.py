from rest_framework.routers import DefaultRouter

from .views import InstituteViewSet

router = DefaultRouter()
router.register('institute', InstituteViewSet)

urlpatterns = router.urls
