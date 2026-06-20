from django.urls import path
from . import views

urlpatterns = [
    path('api/reviews/', views.ReviewList.as_view(), name='review-list'),
    path('api/reviews/submit/', views.ReviewCreate.as_view(), name='review-submit'),
    path('api/reviews/<int:pk>/', views.ReviewDetail.as_view(), name='review-detail'),
    path('api/analytics/', views.AnalyticsDashboardView.as_view(), name='analytics-dashboard'),
]