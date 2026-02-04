from rest_framework.routers import DefaultRouter
from .views import PanelDeviceViewSet, DeviceObservationCenterViewSet, DashboardViewSet

router = DefaultRouter()
router.register(r'panel-devices', PanelDeviceViewSet, basename='panel-device')
router.register(r'centers', DeviceObservationCenterViewSet, basename='device-observation-center')
router.register(r'dashboard', DashboardViewSet, basename='dashboard')

urlpatterns = router.urls
