from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from datetime import date
from .models import Plano,Aluno,Instrutor,Turma,Pagamento
from .serializers import PlanoSerializer,AlunoSerializer,InstrutorSerializer,TurmaSerializer,PagamentoSerializer

class PlanoViewSet(viewsets.ModelViewSet):
    queryset=Plano.objects.all()
    serializer_class=PlanoSerializer

class AlunoViewSet(viewsets.ModelViewSet):
    queryset=Aluno.objects.all()
    serializer_class=AlunoSerializer
    def get_queryset(self):
        qs=Aluno.objects.all()
        s=self.request.query_params.get('status')
        if s: qs=qs.filter(status=s)
        return qs

class InstrutorViewSet(viewsets.ModelViewSet):
    queryset=Instrutor.objects.all()
    serializer_class=InstrutorSerializer

class TurmaViewSet(viewsets.ModelViewSet):
    queryset=Turma.objects.all()
    serializer_class=TurmaSerializer

class PagamentoViewSet(viewsets.ModelViewSet):
    queryset=Pagamento.objects.all()
    serializer_class=PagamentoSerializer
    @action(detail=True,methods=['patch'],url_path='confirmar-pagamento')
    def confirmar_pagamento(self,request,pk=None):
        p=self.get_object()
        p.status='PAGO'
        p.data_pagamento=date.today()
        p.forma_pagamento=request.data.get('forma_pagamento','PIX')
        p.save()
        return Response(PagamentoSerializer(p).data)
