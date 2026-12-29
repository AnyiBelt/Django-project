#API Backend REST con Django, MySQL y Twitch 
Este proyecto consiste en una **API RESTful** desarrollada en Python utilizando **Django** y **Django REST Framework (DRF)**. Implementa un sistema completo de gestión de usuarios y almacenamiento de preferencias de streamers en una base de datos **MySQL**, además de conectarse e integrar datos en tiempo real desde la **API externa de Twitch**. 

--- 

## Tecnologías Utilizadas 
* **Lenguaje:** Python 3.x 
* **Framework:** Django 5.x 
* **Toolkit API:** Django REST Framework 
* **Base de Datos:** MySQL (a través de `mysqlclient`) 
* **Peticiones HTTP:** `requests` (Integración con Twitch) 
* **Gestión de Entorno:** `python-dotenv` 

---

## 📁 Estructura del Proyecto 

```text 
Django-project/ 
├── .env.example            # Plantilla para variables de entorno 
├── .gitignore              # Exclusión de archivos sensibles (.env) 
├── README.md               # Documentación general del repositorio 
├── requirements.txt        # Lista de dependencias del proyecto 
├── manage.py 
├── mi_proyecto/            # Configuración principal de Django 
│   ├── settings.py 
│   └── urls.py             # Enrutador global (/api/) 
└── usuarios_app/           # Aplicación principal 
    ├── migrations/         # Planos de migración para MySQL 
    ├── models.py           # Modelos Usuario y PreferenciaStreamer 
    ├── serializers.py      # Transformadores JSON de DRF 
    ├── views.py            # Controladores CRUD y consultas 
    ├── urls.py             # Rutas locales de la aplicación 
    └── twitch_service.py   # Servicio de conexión con la API de Twitch