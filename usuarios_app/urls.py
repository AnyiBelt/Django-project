from django.urls import path

from .views import (
    usuarios_list_create,
    usuario_detail, 
    preferencias_list_create, 
    buscar_streamer_twitch
)

urlpatterns = [
    path('usuarios/', usuarios_list_create),
    path('usuarios/<int:id>/',usuario_detail),
    path('preferencias/',preferencias_list_create),
    path('twitch/<str:streamer_name>/', buscar_streamer_twitch),
]
