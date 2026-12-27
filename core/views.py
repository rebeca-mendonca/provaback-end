from django.db import transaction
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Financiador, AreaTecnologica, Colaborador, Projeto
from .serializer import (FinanciadorSerializer, AreaTecnologicaSerializer, ColaboradorListSerializer, ColaboradorDetailSerializer, ProjetoListSerializer, ProjetoDetailSerializer)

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
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nome', 'cpf']
    ordering_fields = ['nome', 'dt_nascimento']

    def get_serializer_class(self):
        if self.action == 'list':
            return ColaboradorListSerializer
        return ColaboradorDetailSerializer

class ProjetoViewSet(viewsets.ModelViewSet):
    queryset = Projeto.objects.all()
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['projeto', 'coordenador', 'financiador__financiador', 'area_tecnologica__area_tecnologica',]
    ordering_fields = ['valor', 'inicio_vigencia', 'fim_vigencia', 'qtd_membros', 'projeto', 'ativo',]

    def get_serializer_class(self):
        if self.action == 'list':
            return ProjetoListSerializer
        return ProjetoDetailSerializer
    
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

    @action(detail=True, methods=['post'])
    def inativar(self, request, pk=None):
        projeto = self.get_object()
        projeto.ativo = False
        projeto.save(update_fields=['ativo'])
        return Response({'status': 'Projeto inativado.'}, status=status.HTTP_200_OK)