from django.db import models

class Filme(models.Model):
  titulo = models.CharField(max_length=100)
  ano = models.IntegerField()
  sinopse = models.TextField()

  def __str__(self):
    return self.titulo
