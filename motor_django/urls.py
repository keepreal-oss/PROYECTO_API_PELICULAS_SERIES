from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views
from rest_framework import permissions
from drf_yasg import openapi
from drf_yasg.views import get_schema_view

from peliculas_series import views

schema_view = get_schema_view(openapi.Info(title='TitanStream API', default_version='v1'), public=True, permission_classes=(permissions.AllowAny,))

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('gestion/', include('peliculas_series.web_urls')),
    path('api/', include('peliculas_series.urls')),
    path('admin/', admin.site.urls),
    path('', views.bienvenida, name='bienvenida'),
]
