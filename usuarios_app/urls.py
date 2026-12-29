from django.urls import path

from .views import (
    usuarios_List_create, 
    usuario_detail, 
    preferencias_list_create, 
    buscar_streamer_twitch
)

urlpatterns = [
    path('usuarios/', usuarios_List_create),
    path('usuarios/<int:id>/',usuario_detail),
    path('preferencias/',preferencias_list_create),
    path('twitch/<str:streamer_name>/', buscar_streamer_twitch)
]
