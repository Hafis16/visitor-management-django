from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VisitorViewSet
from .redirect_view import root_redirect

router = DefaultRouter()
router.register(r'visitors', VisitorViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('', root_redirect),
]
