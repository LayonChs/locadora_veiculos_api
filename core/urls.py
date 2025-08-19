from django.contrib import admin
from django.urls import path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from locadora.views import healthcheck

urlpatterns = [
    path('admin/', admin.site.urls),

    # OpenAPI/Swagger
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # Healthcheck para testar rápido
    path('health/', healthcheck, name='health'),
]
