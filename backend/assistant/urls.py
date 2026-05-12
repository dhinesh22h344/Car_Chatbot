from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (
    CarViewSet, CarIssueViewSet, MaintenanceTipViewSet,
    WarningLightViewSet, ServiceHistoryViewSet, chat, suggestions,
)

router = DefaultRouter()
router.register('cars', CarViewSet, basename='car')
router.register('issues', CarIssueViewSet, basename='issue')
router.register('tips', MaintenanceTipViewSet, basename='tip')
router.register('warning-lights', WarningLightViewSet, basename='warning-light')
router.register('service-history', ServiceHistoryViewSet, basename='service-history')

urlpatterns = [
    path('', include(router.urls)),
    path('chat/', chat, name='chat'),
    path('suggestions/', suggestions, name='suggestions'),
]
