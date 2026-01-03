from django.urls import include, path

from rest_framework import routers

from .views import TripViewSet, ELDLogViewSet, FuelStopViewSet, DailyLogSheetViewSet

router = routers.DefaultRouter()

router.register(r'trips', TripViewSet, basename='trips')
router.register(r'eld_logs', ELDLogViewSet, basename='eld_logs')
router.register(r'fuel_stop', FuelStopViewSet, basename='fuel_stop')
router.register(r'dalily_logs', DailyLogSheetViewSet, basename='dalily_logs')

urlpatterns = [
    path('', include(router.urls)),
]