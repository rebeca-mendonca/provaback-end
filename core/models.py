from django.db import models

class Financiador(models.Model):
    id_financiador= models.AutoField(primary_key=True)
    financiador = models.CharField(max_length=100)

    class Meta:
        db_table= 'tb_financiadores' #nao entendi esse db ainda
        verbose_name = 'Financiador'
        verbose_name_plural = 'Financiadores' #plural que iasmin falou
        ordering = ['financiador'] #coloca em ordem alfabetcia

    def __str__(self):
        return self.financiador

class AreaTecnologica (models.Model):
    id_area_tecnologica = models.AutoField(primary_key=True)
    area_tecnologica = models.CharField(max_length=100)

    class Meta:
        db_table = 'tb_areas_tecnologicas'
        verbose_name = 'Área Tecnológica'
        verbose_name_plural = 'Áreas Tecnológicas'
        ordering = ['area_tecnologica']

    def __str__(self):
        return self.area_tecnologica

class Colaborador (models.Model):
    id_colaborador = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14)
    dt_nascimento= models.DateField()

    class Meta:
        db_table = 'tb_colaboradores'
        verbose_name = 'Colaborador'
        verbose_name_plural = 'Colaboradores'
        ordering = ['nome', 'cpf']

    #data dando erro - indo ano primerio

    def __str__(self):
        dt_formatada = self.dt_nascimento.strftime('%d/%m/%Y') if self.dt_nascimento else ''
        return f"{self.nome} - CPF: {self.cpf} - NASCIMENTO: {dt_formatada}"

class Projeto(models.Model):
    id_projeto = models.AutoField(primary_key=True)
    projeto = models.CharField(max_length=100)

    financiador = models.ForeignKey(Financiador, on_delete=models.PROTECT, related_name='projetos', db_column='id_financiador')
    area_tecnologica = models.ForeignKey(AreaTecnologica, on_delete=models.PROTECT, related_name='projetos', db_column='id_area_tecnologica')

    coordenador = models.CharField(max_length=100)

    ativo = models.BooleanField(default=True) #statis do projeto bolean como a regra de negocio

    #datas dos prpojetos
    inicio_vigencia = models.DateField()
    fim_vigencia = models.DateField()

    valor = models.DecimalField(max_digits=12, decimal_places=2)
    qtd_membros = models.IntegerField(default=0) #regra de negocio diz pra atualizar baseado na quantidade de colaboradores na equipe (* ainda nao sei fazer)

    equipe = models.ManyToManyField(Colaborador, related_name= 'projetos', blank=True) #pode ser vazio

    class Meta:
        db_table = "tb_projetos"
        verbose_name = "Projeto"
        verbose_name_plural = "Projetos"
        ordering = ['-ativo', '-inicio_vigencia', 'projeto']

    def __str__(self):
        return self.projeto

