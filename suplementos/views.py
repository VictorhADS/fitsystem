from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import F
from .models import Categoria,Suplemento,Cliente,Venda
from .serializers import CategoriaSerializer,SuplementoSerializer,ClienteSerializer,VendaSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset=Categoria.objects.all()
    serializer_class=CategoriaSerializer

class SuplementoViewSet(viewsets.ModelViewSet):
    queryset=Suplemento.objects.all()
    serializer_class=SuplementoSerializer
    @action(detail=False,methods=['get'],url_path='estoque-baixo')
    def estoque_baixo(self,request):
        items=Suplemento.objects.filter(ativo=True,estoque__lte=F('estoque_minimo'))
        return Response({'total':items.count(),'suplementos':SuplementoSerializer(items,many=True).data})

class ClienteViewSet(viewsets.ModelViewSet):
    queryset=Cliente.objects.all()
    serializer_class=ClienteSerializer

class VendaViewSet(viewsets.ModelViewSet):
    queryset=Venda.objects.all()
    serializer_class=VendaSerializer
    def get_queryset(self):
        qs=Venda.objects.all()
        s=self.request.query_params.get('status')
        if s: qs=qs.filter(status=s)
        return qs
    @action(detail=False,methods=['get'],url_path='relatorio')
    def relatorio(self,request):
        vendas=Venda.objects.filter(status='CONFIRMADA')
        return Response({'total_vendas_confirmadas':vendas.count(),'receita_total':round(sum(v.valor_total for v in vendas),2)})
    @action(detail=True,methods=['patch'],url_path='confirmar')
    def confirmar_venda(self,request,pk=None):
        v=self.get_object(); v.status='CONFIRMADA'; v.save()
        return Response(VendaSerializer(v).data)
    @action(detail=True,methods=['patch'],url_path='cancelar')
    def cancelar_venda(self,request,pk=None):
        v=self.get_object(); v.status='CANCELADA'; v.save()
        return Response(VendaSerializer(v).data)
