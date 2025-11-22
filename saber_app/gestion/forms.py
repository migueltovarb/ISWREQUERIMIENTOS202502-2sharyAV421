from django import forms
from django.contrib.auth.models import User
from .models import Grade

class GradeForm(forms.ModelForm):
    activity_name = forms.CharField(
        max_length=100,
        required=True,
        label="Nombre de la actividad"
    )

    class Meta:
        model = Grade
        fields = ['student', 'subject', 'activity_name', 'value']
        widgets = {
            'value': forms.NumberInput(attrs={'step': '0.01', 'min': 0, 'max': 5})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # SOLO estudiantes (usuarios que NO son staff)
        self.fields['student'].queryset = User.objects.filter(is_staff=False)
