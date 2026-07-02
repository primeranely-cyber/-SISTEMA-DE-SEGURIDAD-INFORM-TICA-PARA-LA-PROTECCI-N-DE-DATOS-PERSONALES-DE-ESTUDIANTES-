from django import forms

from .models import Estudiante


class EstudianteForm(forms.ModelForm):

    class Meta:

        model = Estudiante

        fields = '__all__'

        widgets = {

            'nombre':forms.TextInput(attrs={'class':'form-control'}),

            'apellido':forms.TextInput(attrs={'class':'form-control'}),

            'ci':forms.TextInput(attrs={'class':'form-control'}),

            'carrera':forms.TextInput(attrs={'class':'form-control'}),

            'telefono':forms.TextInput(attrs={'class':'form-control'}),

            'correo':forms.EmailInput(attrs={'class':'form-control'}),

        }