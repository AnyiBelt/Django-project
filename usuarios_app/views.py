from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .serializers import UsuarioSerializer, PreferenciaStreamerSerializer
from .twitch_service import obtener_datos_streamer
from .models import Usuario, PreferenciaStreamer

@api_view(['GET','POST'])
def usuarios_list_create(request):
    if request.method == 'GET':
        usuarios = Usuario.objects.all()
        serializer = UsuarioSerializer(usuarios, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = UsuarioSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET','POST'])
def preferencias_list_create(request):
    if request.method == 'GET':
        preferencias=PreferenciaStreamer.objects.all()
        serializer=PreferenciaStreamerSerializer(preferencias, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = PreferenciaStreamerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def buscar_streamer_twitch(request, streamer_name):
    datos=obtener_datos_streamer(streamer_name)
    if datos is not None:
        return Response(datos, status=status.HTTP_200_OK)
    return Response({"error":"Streamer no encontrado"}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET', 'PUT', 'DELETE'])
def usuario_detail(request, id):
    usuario=get_object_or_404(Usuario,pk=id)
    if request.method == 'GET':
        serializer=UsuarioSerializer(usuario)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer=UsuarioSerializer(usuario, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        usuario.delete()
        return Response({"mensaje":"Usuario Eliminado Exitosamente"}, status=status.HTTP_200_OK)