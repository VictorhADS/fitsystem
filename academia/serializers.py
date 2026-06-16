from rest_framework import serializers
from .models import Plano,Aluno,Instrutor,Turma,Pagamento

class PlanoSerializer(serializers.ModelSerializer):
    total_alunos=serializers.SerializerMethodField()
    class Meta:
        model=Plano
        fields='__all__'
    def get_total_alunos(self,obj): return obj.alunos.count()

class AlunoSerializer(serializers.ModelSerializer):
    plano_nome=serializers.CharField(source='plano.nome',read_only=True)
    class Meta:
        model=Aluno
        fields='__all__'

class InstrutorSerializer(serializers.ModelSerializer):
    total_turmas=serializers.SerializerMethodField()
    class Meta:
        model=Instrutor
        fields='__all__'
    def get_total_turmas(self,obj): return obj.turmas.count()

class TurmaSerializer(serializers.ModelSerializer):
    instrutor_nome=serializers.CharField(source='instrutor.nome',read_only=True)
    total_alunos=serializers.SerializerMethodField()
    vagas_disponiveis=serializers.SerializerMethodField()
    class Meta:
        model=Turma
        fields='__all__'
    def get_total_alunos(self,obj): return obj.alunos.count()
    def get_vagas_disponiveis(self,obj): return obj.capacidade_maxima-obj.alunos.count()

class PagamentoSerializer(serializers.ModelSerializer):
    aluno_nome=serializers.CharField(source='aluno.nome',read_only=True)
    class Meta:
        model=Pagamento
        fields='__all__'
