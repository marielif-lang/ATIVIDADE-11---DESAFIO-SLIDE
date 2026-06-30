from django.contrib import admin
from .models import Filme  # Importa o modelo que criamos

# Registra o Filme no site de administração
admin.site.register(Filme)