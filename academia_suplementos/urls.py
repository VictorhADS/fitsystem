from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def api_root(request):
    return JsonResponse({'sistema': 'FitSystem', 'status': 'online'})

urlpatterns = [
    path('', api_root),
    path('admin/', admin.site.urls),
    path('academia/', include('academia.urls')),
    path('suplementos/', include('suplementos.urls')),
]
