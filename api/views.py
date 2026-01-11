from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import ArtProduct, Commission, User
from .serializers import ArtProductSerializer, CommissionSerializer, UserSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class ArtProductViewSet(viewsets.ModelViewSet):
    queryset = ArtProduct.objects.all()
    serializer_class = ArtProductSerializer

class CommissionViewSet(viewsets.ModelViewSet):
    queryset = Commission.objects.all()
    serializer_class = CommissionSerializer

    def perform_create(self, serializer):
        # Asigna automáticamente el cliente que hace la petición
        # (Para fines prácticos en el video, usaremos el primer usuario si no hay login)
        cliente = self.request.user if self.request.user.is_authenticated else User.objects.first()
        serializer.save(cliente=cliente)