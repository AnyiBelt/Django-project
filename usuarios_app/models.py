from django.db import models

class Usuario(models.Model):
    nombre=models.CharField(max_length=50)
    apellido= models.CharField(max_length=50)
    correo=models.EmailField(unique=True, max_length=254)
    registro= models.DateTimeField(auto_now=False, auto_now_add=True)
    
    def __str__(self): return f"{self.nombre} {self.apellido} {self.registro}"

class PreferenciaStreamer(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    streamer= models.CharField( max_length=50)
    alertas = models.BooleanField(default=True)
    fecha_agregado= models.DateTimeField(auto_now=False, auto_now_add=True)
    
    def __str__(self): return f"{self.usuario.nombre} -> {self.streamer}"