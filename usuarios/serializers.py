from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Perfil

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class PerfilSerializer(serializers.ModelSerializer):
    user = UsuarioSerializer()

    class Meta:
        model = Perfil
        fields = ['user', 'rol']
