from django.db import models

class Categoria(models.Model):
    nome=models.CharField(max_length=100)
    descricao=models.TextField(blank=True)
    ativa=models.BooleanField(default=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.nome

class Suplemento(models.Model):
    nome=models.CharField(max_length=150)
    marca=models.CharField(max_length=100)
    categoria=models.ForeignKey(Categoria,on_delete=models.SET_NULL,null=True,blank=True,related_name='suplementos')
    descricao=models.TextField(blank=True)
    preco_custo=models.DecimalField(max_digits=8,decimal_places=2)
    preco_venda=models.DecimalField(max_digits=8,decimal_places=2)
    estoque=models.IntegerField(default=0)
    estoque_minimo=models.IntegerField(default=5)
    peso_gramas=models.IntegerField(null=True,blank=True)
    sabor=models.CharField(max_length=50,blank=True)
    ativo=models.BooleanField(default=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return self.nome
    @property
    def estoque_baixo(self): return self.estoque<=self.estoque_minimo
    @property
    def margem_lucro(self): return round(((self.preco_venda-self.preco_custo)/self.preco_custo)*100,2) if self.preco_custo>0 else 0

class Cliente(models.Model):
    nome=models.CharField(max_length=150)
    cpf=models.CharField(max_length=14,unique=True)
    email=models.EmailField(unique=True)
    telefone=models.CharField(max_length=20)
    endereco=models.CharField(max_length=255,blank=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return self.nome

class Venda(models.Model):
    STATUS=[('PENDENTE','Pendente'),('CONFIRMADA','Confirmada'),('CANCELADA','Cancelada'),('ENTREGUE','Entregue')]
    FORMAS=[('DINHEIRO','Dinheiro'),('PIX','PIX'),('CARTAO_CREDITO','Cartao'),('BOLETO','Boleto')]
    cliente=models.ForeignKey(Cliente,on_delete=models.CASCADE,related_name='vendas')
    data_venda=models.DateTimeField(auto_now_add=True)
    status=models.CharField(max_length=12,choices=STATUS,default='PENDENTE')
    forma_pagamento=models.CharField(max_length=20,choices=FORMAS)
    desconto=models.DecimalField(max_digits=5,decimal_places=2,default=0)
    observacao=models.TextField(blank=True)
    criado_em=models.DateTimeField(auto_now_add=True)
    atualizado_em=models.DateTimeField(auto_now=True)
    def __str__(self): return f'Venda #{self.id}'
    @property
    def valor_total(self): return round(sum(i.subtotal for i in self.itens.all())-float(self.desconto),2)

class ItemVenda(models.Model):
    venda=models.ForeignKey(Venda,on_delete=models.CASCADE,related_name='itens')
    suplemento=models.ForeignKey(Suplemento,on_delete=models.CASCADE)
    quantidade=models.IntegerField()
    preco_unitario=models.DecimalField(max_digits=8,decimal_places=2)
    @property
    def subtotal(self): return float(self.quantidade*self.preco_unitario)
