from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CodeFileViewSet, AnalysisJobViewSet, AnalysisResultViewSet

router = DefaultRouter()
router.register(r'codefiles', CodeFileViewSet, basename='codefile') # <<< أضف basename
router.register(r'analysis-jobs', AnalysisJobViewSet, basename='analysis-job') # <<< أضف basename
router.register(r'analysis-results', AnalysisResultViewSet, basename='analysis-result') # <<< أضف basename

urlpatterns = [
    path('', include(router.urls)),
]
