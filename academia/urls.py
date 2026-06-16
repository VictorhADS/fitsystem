from rest_framework.routers import DefaultRouter
from django.urls import path,include
from .views import PlanoViewSet,AlunoViewSet,InstrutorViewSet,TurmaViewSet,PagamentoViewSet
router=DefaultRouter()
router.register(r'planos',PlanoViewSet)
router.register(r'alunos',AlunoViewSet)
router.register(r'instrutores',InstrutorViewSet)
router.register(r'turmas',TurmaViewSet)
router.register(r'pagamentos',PagamentoViewSet)
urlpatterns=[path('',include(router.urls))]
