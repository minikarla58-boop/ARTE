from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, ArtProductViewSet, CommissionViewSet


router = DefaultRouter()
router.register(r'usuarios', UserViewSet)
router.register(r'productos', ArtProductViewSet)
router.register(r'encargos', CommissionViewSet)

urlpatterns = [
    path('', include(router.urls)),
]