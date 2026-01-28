from .models import Project
from rest_framework import viewsets, permissions
from .serializers import ProjectSerializer

##esta función va a setear quienes tienen capacidades de modificar etc
class ProjectViewSet(viewsets.ModelViewSet):
  ##estos serian todos los objetos
  queryset = Project.objects.all()
  permission_classes = [permissions.AllowAny]
  serializer_class = ProjectSerializer