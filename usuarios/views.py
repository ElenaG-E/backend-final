from rest_framework import generics, permissions
from django.contrib.auth.models import User
from .models import Perfil
from .serializers import UsuarioSerializer, PerfilSerializer

class RegistroView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UsuarioSerializer

class PerfilView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return Perfil.objects.get(user=self.request.user)
