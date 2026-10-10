from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (AreaTecnologicaViewSet, ColaboradorViewSet, FinanciadorViewSet, ProjetoViewSet,)

router = DefaultRouter()
router.register(r'financiadores', FinanciadorViewSet)
router.register(r'areas-tecnologicas', AreaTecnologicaViewSet)
router.register(r'colaboradores', ColaboradorViewSet)
router.register(r'projetos', ProjetoViewSet)

urlpatterns = [path('', include(router.urls)),]