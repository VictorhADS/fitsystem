from django.db import models

class Plano(models.Model):
    TIPOS=[('MENSAL','Mensal'),('TRIMESTRAL','Trimestral'),('SEMESTRAL','Semestral'),('ANUAL','Anual')]
    nome=models.CharField(max_length=100)
    tipo=models.CharField(max_length=20,choices=TIPOS)
    valor=models.DecimalField(max_digits=8,decimal_places=2)
    descricao=models.TextField(blank=True)
    ativo=models.BooleanField(default=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return self.nome

class Aluno(models.Model):
    STATUS=[('ATIVO','Ativo'),('INATIVO','Inativo'),('SUSPENSO','Suspenso')]
    nome=models.CharField(max_length=150)
    cpf=models.CharField(max_length=14,unique=True)
    email=models.EmailField(unique=True)
    telefone=models.CharField(max_length=20)
    data_nascimento=models.DateField()
    sexo=models.CharField(max_length=1)
    endereco=models.CharField(max_length=255,blank=True)
    plano=models.ForeignKey(Plano,on_delete=models.SET_NULL,null=True,blank=True,related_name='alunos')
    status=models.CharField(max_length=10,choices=STATUS,default='ATIVO')
    data_matricula=models.DateField(auto_now_add=True)
    data_vencimento=models.DateField(null=True,blank=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return self.nome

class Instrutor(models.Model):
    nome=models.CharField(max_length=150)
    cpf=models.CharField(max_length=14,unique=True)
    email=models.EmailField(unique=True)
    telefone=models.CharField(max_length=20)
    cref=models.CharField(max_length=20,unique=True)
    especialidade=models.CharField(max_length=20)
    salario=models.DecimalField(max_digits=8,decimal_places=2)
    ativo=models.BooleanField(default=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return self.nome

class Turma(models.Model):
    nome=models.CharField(max_length=100)
    modalidade=models.CharField(max_length=50)
    instrutor=models.ForeignKey(Instrutor,on_delete=models.SET_NULL,null=True,blank=True,related_name='turmas')
    alunos=models.ManyToManyField(Aluno,related_name='turmas',blank=True)
    dia_semana=models.CharField(max_length=3)
    horario_inicio=models.TimeField()
    horario_fim=models.TimeField()
    capacidade_maxima=models.IntegerField(default=20)
    ativa=models.BooleanField(default=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return self.nome

class Pagamento(models.Model):
    STATUS=[('PENDENTE','Pendente'),('PAGO','Pago'),('CANCELADO','Cancelado'),('ATRASADO','Atrasado')]
    FORMAS=[('DINHEIRO','Dinheiro'),('PIX','PIX'),('CARTAO_CREDITO','Cartao'),('BOLETO','Boleto')]
    aluno=models.ForeignKey(Aluno,on_delete=models.CASCADE,related_name='pagamentos')
    plano=models.ForeignKey(Plano,on_delete=models.SET_NULL,null=True,blank=True)
    valor=models.DecimalField(max_digits=8,decimal_places=2)
    data_vencimento=models.DateField()
    data_pagamento=models.DateField(null=True,blank=True)
    forma_pagamento=models.CharField(max_length=20,choices=FORMAS,blank=True)
    status=models.CharField(max_length=10,choices=STATUS,default='PENDENTE')
    observacao=models.TextField(blank=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return f'Pagamento {self.aluno.nome}'
