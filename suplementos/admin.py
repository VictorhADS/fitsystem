from django.contrib import admin
from .models import Categoria,Suplemento,Cliente,Venda,ItemVenda
admin.site.register(Categoria)
admin.site.register(Suplemento)
admin.site.register(Cliente)
admin.site.register(Venda)
admin.site.register(ItemVenda)
