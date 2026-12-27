from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Usuario, PreferenciaStreamer
from dotenv import load_dotenv
import requests

load_dotenv()

