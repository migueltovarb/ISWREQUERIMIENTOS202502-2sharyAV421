from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views

from gestion.views import (
    home,
    registrar_calificacion,
    calificacion_registrada,
    mis_calificaciones,
    reporte_rendimiento,
    exportar_excel,
    exportar_pdf,
    logout_view,   # <-- ESTA ES NUESTRA VISTA DE LOGOUT
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # INICIO
    path('', home, name='home'),

    # LOGIN
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='login.html'),
        name='login'
    ),

    # LOGOUT (USANDO NUESTRA PROPIA VISTA)
    path('logout/', logout_view, name='logout'),

    # MÓDULO DOCENTE
    path('registrar/', registrar_calificacion, name='registrar_calificacion'),
    path('registrada/', calificacion_registrada, name='calificacion_registrada'),

    # MÓDULO ESTUDIANTE
    path('mis-notas/', mis_calificaciones, name='mis_calificaciones'),

    # REPORTES
    path('reporte/', reporte_rendimiento, name='reporte_rendimiento'),
    path('reporte/excel/', exportar_excel, name='exportar_excel'),
    path('reporte/pdf/', exportar_pdf, name='exportar_pdf'),
]
