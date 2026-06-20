from django.urls import path
from . import views

urlpatterns = [
    path('api/research/', views.ArticleList.as_view(), name='article-list'),
    path('api/research/<int:pk>/', views.ArticleDetail.as_view(), name='article-detail'),
    
]