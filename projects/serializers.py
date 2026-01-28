from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer): ##convierte un modelo en datos que pueden ser consultados
  class Meta:
    ##coloco el modelo que quiero usar y los campos que pueden ser consultados
    model = Project
    fields = ('id', 'title', 'description', 'tecnology','created_at')
    ## este solo se puede leer --v
    read_only_fields = ('created_at', ) ##esto debe ser una tupla 