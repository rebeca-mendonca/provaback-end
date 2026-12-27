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

class ColaboradorListSerializer(serializers.ModelSerializer):
    #retorna apenas os campos essenciais
    class Meta:
        model = Colaborador
        fields= ['id_colaborador', 'nome', 'cpf']

class ColaboradorDetailSerializer(serializers.ModelSerializer):
    #todos
    class Meta:
        model = Colaborador
        fields = '__all__' 
    def validate_cpf(self, value):
        cpf = ''.join(filter(str.isdigit, value))

        if len(cpf) != 11:
            raise serializers.ValidationError('CPF deve ter 11 dígitos.')

        existe = Colaborador.objects.filter(cpf=cpf)
        if self.instance:
            existe =existe.exclude(pk=self.instance.pk)
        if existe.exists():
            raise serializers.ValidationError('Já existe um colaborador com esse CPF.')

        return cpf

class ProjetoListSerializer(serializers.ModelSerializer):
    financiador_nome = serializers.CharField(source='financiador.financiador', read_only=True)
    class Meta:
        model = Projeto
        fields = ['id_projeto', 'projeto', 'coordenador', 'ativo', 'qtd_membros', 'financiador_nome']

class ProjetoDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Projeto
        fields = '__all__' 
        read_only_fields = ['qtd_membros'] #somente leitura na quantidade de memebros pq será feita no views

    def validate(self, data):
        inicio = data.get('inicio_vigencia', getattr(self.instance, 'inicio_vigencia', None))
        fim= data.get('fim_vigencia', getattr(self.instance, 'fim_vigencia', None))

        if inicio and fim and inicio > fim:
            raise serializers.ValidationError({'fim_vigencia': 'A data de fim não pode ser anterior à data de início.'})

        return data