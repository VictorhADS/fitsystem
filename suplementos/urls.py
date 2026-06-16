from rest_framework.routers import DefaultRouter
from django.urls import path,include
from .views import CategoriaViewSet,SuplementoViewSet,ClienteViewSet,VendaViewSet
router=DefaultRouter()
router.register(r'categorias',CategoriaViewSet)
router.register(r'suplementos',SuplementoViewSet)
router.register(r'clientes',ClienteViewSet)
router.register(r'vendas',VendaViewSet)
urlpatterns=[path('',include(router.urls))]
