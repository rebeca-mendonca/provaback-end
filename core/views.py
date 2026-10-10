from django.db import transaction
from rest_framework import filters, viewsets
from .models import Financiador, AreaTecnologica, Colaborador, Projeto
from .serializer import (FinanciadorSerializer, AreaTecnologicaSerializer, ColaboradorSerializer, ProjetoSerializer)

class FinanciadorViewSet(viewsets.ModelViewSet):
    queryset = Financiador.objects.all()
    serializer_class = FinanciadorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['financiador']
    ordering_fields = ['financiador']

class AreaTecnologicaViewSet(viewsets.ModelViewSet):
    queryset = AreaTecnologica.objects.all()
    serializer_class = AreaTecnologicaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['area_tecnologica']
    ordering_fields = ['area_tecnologica']

class ColaboradorViewSet(viewsets.ModelViewSet):
    queryset = Colaborador.objects.all()
    serializer_class = ColaboradorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nome', 'cpf']
    ordering_fields = ['nome', 'dt_nascimento']

class ProjetoViewSet(viewsets.ModelViewSet):
    queryset = Projeto.objects.all()
    serializer_class = ProjetoSerializer

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['projeto', 'coordenador', 'financiador__financiador', 'area_tecnologica__area_tecnologica',]
    ordering_fields = ['valor', 'inicio_vigencia', 'fim_vigencia', 'qtd_membros', 'projeto', 'ativo',]

    def perform_create(self, serializer):
        with transaction.atomic():
            projeto = serializer.save()
            projeto.qtd_membros = projeto.equipe.count()
            projeto.save(update_fields=['qtd_membros'])

    def perform_update(self, serializer):
        with transaction.atomic():
            projeto = serializer.save()
            projeto.qtd_membros = projeto.equipe.count()
            projeto.save(update_fields=['qtd_membros'])