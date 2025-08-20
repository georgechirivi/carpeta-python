from django import forms
from .models import EntradaBlog



class ContactoForm(forms.Form):
    nombre = forms.CharField(max_length=100, label='Nombre')
    email = forms.EmailField(label='Correo electrónico')
    mensaje = forms.CharField(widget=forms.Textarea, label='Mensaje')

# core/forms.py




class EntradaBlogForm(forms.ModelForm):
    class Meta:
        model = EntradaBlog
        fields = ['titulo', 'contenido', 'autor']