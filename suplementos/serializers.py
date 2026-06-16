from rest_framework import serializers
from .models import Categoria,Suplemento,Cliente,Venda,ItemVenda

class CategoriaSerializer(serializers.ModelSerializer):
    total_suplementos=serializers.SerializerMethodField()
    class Meta:
        model=Categoria
        fields='__all__'
    def get_total_suplementos(self,obj): return obj.suplementos.count()

class SuplementoSerializer(serializers.ModelSerializer):
    categoria_nome=serializers.CharField(source='categoria.nome',read_only=True)
    estoque_baixo=serializers.BooleanField(read_only=True)
    margem_lucro=serializers.FloatField(read_only=True)
    class Meta:
        model=Suplemento
        fields='__all__'

class ClienteSerializer(serializers.ModelSerializer):
    total_compras=serializers.SerializerMethodField()
    class Meta:
        model=Cliente
        fields='__all__'
    def get_total_compras(self,obj): return obj.vendas.filter(status='CONFIRMADA').count()

class ItemVendaSerializer(serializers.ModelSerializer):
    subtotal=serializers.FloatField(read_only=True)
    class Meta:
        model=ItemVenda
        fields='__all__'

class VendaSerializer(serializers.ModelSerializer):
    cliente_nome=serializers.CharField(source='cliente.nome',read_only=True)
    itens=ItemVendaSerializer(many=True,read_only=True)
    valor_total=serializers.FloatField(read_only=True)
    total_itens=serializers.SerializerMethodField()
    class Meta:
        model=Venda
        fields='__all__'
    def get_total_itens(self,obj): return obj.itens.count()
