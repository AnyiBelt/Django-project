import os
import requests
from dotenv import load_dotenv

load_dotenv()
TWITCH_CLIENT_ID = os.getenv('TWITCH_CLIENT_ID') 
TWITCH_CLIENT_SECRET = os.getenv('TWITCH_CLIENT_SECRET')

def obtener_token_twitch():
    try:
        url = 'https://id.twitch.tv/oauth2/token'
        payload = {
            "client_id" : os.getenv('TWITCH_CLIENT_ID'),
            "client_secret" : os.getenv('TWITCH_CLIENT_SECRET'),
            "grant_type" : "client_credentials"
        }
        respuesta = requests.post(url, data=payload)
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            return datos.get('access_token')
        return None
    except Exception as e:
        print(f"Error al consultar Twitch: {e}")
        return None

def obtener_datos_streamer(streamer_name):
    try:
        token = obtener_token_twitch()
        url = 'https://api.twitch.tv/helix/users?login='+streamer_name
        headers = {
            "Client-ID": os.getenv('TWITCH_CLIENT_ID'),
            "Authorization" : f'Bearer {token}'
        }
        respuesta=requests.get(url,headers=headers)
            
        if respuesta.status_code == 200:
            response=respuesta.json()
            return response.get('data') 
        return None
    except Exception as e:
        print(f"Error al consultar Twitch: {e}")
        return None