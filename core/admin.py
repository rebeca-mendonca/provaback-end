from django.contrib import admin
from .models import Financiador, AreaTecnologica, Colaborador, Projeto

@admin.register(Financiador)
class FinanciadorAdmin(admin.ModelAdmin):
    list_display = ('id_financiador', 'financiador')
    search_fields = ('financiador',)

@admin.register(AreaTecnologica)
class AreaTecnologicaAdmin(admin.ModelAdmin):
    list_display = ('id_area_tecnologica', 'area_tecnologica')
    search_fields =('area_tecnologica', )

@admin.register(Colaborador)
class ColaboradorAdmin(admin.ModelAdmin):
    list_display =('id_colaborador', 'nome', 'cpf', 'dt_nascimento')
    search_fields = ('nome', 'cpf')

@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display= ('id_projeto', 'projeto', 'financiador', 'area_tecnologica', 'coordenador', 'ativo', 'valor', 'qtd_membros',)
    list_filter = ('ativo', 'financiador', 'area_tecnologica')
    search_fields = ('projeto', 'coordenador')
    filter_horizontal= ('equipe',)