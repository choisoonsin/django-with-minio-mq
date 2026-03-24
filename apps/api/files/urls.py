from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.api.files.views import FileViewSet

router = DefaultRouter()
router.register(r'files', FileViewSet)

urlpatterns = [
    path('', include(router.urls)),
]