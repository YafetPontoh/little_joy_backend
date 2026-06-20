from django.urls import path, include
from rest_framework.routers import DefaultRouter
# PASTIKAN ActivityDetail IKUT DI-IMPORT DI SINI
from .views import (ActivityList, ActivityDetail, SurveyDashboardAPI, SurveyImportAPI, 
SurveySummaryViewSet, HeroSlideViewSet, RecentLogsAPI, ParentsLoveViewSet, SurveyHighlightViewSet, ContactMessageCreateAPIView, ContactMessageListAPIView)
from rest_framework.authtoken.views import obtain_auth_token

router = DefaultRouter()
router.register(r'survey-summary', SurveySummaryViewSet)
router.register(r'hero-slides', HeroSlideViewSet)
router.register(r'parents-love', ParentsLoveViewSet, basename='parents-love')
router.register(r'survey-highlights', SurveyHighlightViewSet, basename='survey-highlights')

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/login/', obtain_auth_token, name='api_token_auth'),
    path('api/recent-logs/', RecentLogsAPI.as_view(), name='recent-logs'),
    
    # RUTE ACTIVITY (NEWS & EVENTS)
    path('api/activities/', ActivityList.as_view(), name='activity-list'),
    path('api/activities/<int:pk>/', ActivityDetail.as_view(), name='activity-detail'), # <-- TAMBAHKAN BARIS INI
    
    path('api/survey-dashboard/', SurveyDashboardAPI.as_view(), name='survey-dashboard'),
    path('api/survey-import/', SurveyImportAPI.as_view(), name='survey-import'),
    path('api/contact/', ContactMessageCreateAPIView.as_view(), name='contact-submit'),
    path('api/contact/messages/', ContactMessageListAPIView.as_view(), name='contact-list'),
]