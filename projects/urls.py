from rest_framework import routers
from .api import ProjectViewSet


router = routers.DefaultRouter()

##aqui registramos la ruta que vamos a usar y en que conjunto de datos esta basado
router.register('api/projects', ProjectViewSet, 'projects' ) ## el tercer argumento es el nombre de la ruta

urlpatterns = router.urls