from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Avg
from django.contrib import messages
from django.contrib.auth import logout

from .forms import GradeForm
from .models import Grade

import pandas as pd
from django.http import HttpResponse

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

@login_required
def home(request):
    # Solo muestra el template de inicio
    return render(request, 'home.html')

@login_required
def registrar_calificacion(request):
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            grade = form.save(commit=False)
            grade.teacher = request.user
            grade.save()
            return redirect('calificacion_registrada')
    else:
        form = GradeForm()

    return render(request, 'registrar_calificacion.html', {'form': form})

@login_required
def calificacion_registrada(request):
    return render(request, 'calificacion_registrada.html')

@login_required
def mis_calificaciones(request):
    # Todas las calificaciones del usuario que está autenticado
    grades = Grade.objects.filter(student=request.user).select_related('subject')
    promedio = grades.aggregate(prom=Avg('value'))['prom']

    return render(request, 'mis_calificaciones.html', {
        'grades': grades,
        'promedio': promedio,
    })
def es_admin(user):
    return user.is_staff  # o user.is_superuser, si quieres solo superusuarios


@user_passes_test(es_admin)
def reporte_rendimiento(request):
    # Promedio por estudiante
    promedios = (
        Grade.objects
        .values('student__id', 'student__username')
        .annotate(promedio=Avg('value'))
        .order_by('student__username')
    )

    return render(request, 'reporte_rendimiento.html', {
        'promedios': promedios,
    })
@user_passes_test(es_admin)
def exportar_excel(request):
    promedios = (
        Grade.objects
        .values('student__username')
        .annotate(promedio=Avg('value'))
        .order_by('student__username')
    )

    # Convertir a tabla
    data = [
        {
            "Estudiante": item['student__username'],
            "Promedio": round(item['promedio'], 2) if item['promedio'] else None
        }
        for item in promedios
    ]

    df = pd.DataFrame(data)

    # Crear archivo Excel en memoria
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename="ReporteRendimiento.xlsx"'

    df.to_excel(response, index=False)

    return response

@user_passes_test(es_admin)
def exportar_pdf(request):
    # Crear respuesta tipo PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="ReporteRendimiento.pdf"'

    p = canvas.Canvas(response, pagesize=letter)

    y = 750
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, y, "Reporte de Rendimiento Académico")
    y -= 40

    p.setFont("Helvetica-Bold", 12)
    p.drawString(100, y, "Estudiante")
    p.drawString(300, y, "Promedio")
    y -= 25

    p.setFont("Helvetica", 11)

    promedios = (
        Grade.objects
        .values('student__username')
        .annotate(promedio=Avg('value'))
        .order_by('student__username')
    )

    for item in promedios:
        p.drawString(100, y, item['student__username'])
        p.drawString(300, y, format(round(item['promedio'], 2), ".2f"))
        y -= 20

        if y < 50:  # Nueva página si se llena
            p.showPage()
            y = 750

    p.showPage()
    p.save()
    return response

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')