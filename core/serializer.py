from rest_framework import serializers
from .models import Financiador, AreaTecnologica, Colaborador, Projeto

class FinanciadorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Financiador  
        fields = '__all__'   # inclusi a todos  os campos no JSON

class AreaTecnologicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = AreaTecnologica
        fields = '__all__' 

class ColaboradorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Colaborador
        fields = '__all__' 

class ProjetoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projeto
        fields = '__all__' 
        read_only_fields = ['qtd_membros'] #somente leitura na quantidade de memebros pq será feita no views