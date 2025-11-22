from django.db import models
from django.contrib.auth.models import User


class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Grade(models.Model):
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='grades'
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='grades'
    )
    # NUEVO CAMPO: nombre de la actividad
    activity_name = models.CharField(
        max_length=100,
        default="Actividad"
    )
    value = models.DecimalField(
        max_digits=3,
        decimal_places=2
    )
    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='grades_given'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.subject.name} - {self.activity_name} ({self.value})"
