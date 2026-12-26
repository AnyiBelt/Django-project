from rest_framework import serializers
from .models import Usuario, PreferenciaStreamer

class PreferenciaStreamerSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreferenciaStreamer
        fields = '__all__'
        
class UsuarioSerializer(serializers.ModelSerializer):
    preferenciastreamer_set=PreferenciaStreamerSerializer(many=True, read_only=True)
    class Meta:
        model = Usuario
        fields= '__all__'