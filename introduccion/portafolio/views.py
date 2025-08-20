from django.shortcuts import render
from django.core.mail import EmailMessage
from .forms import ContactoForm
from .models import EntradaBlog
from .models import Proyectos
from .models import Habilidad
from .forms import EntradaBlogForm
from django.contrib.auth.decorators import login_required
from .models import Perfil
from .models import Testimonio



def index(request):
    return render(request, 'portafolio/index.html')

def proyectos(request):
    lista_proyectos = Proyectos.objects.all()
    return render(request, 'portafolio/proyectos.html', {'proyectos': lista_proyectos})


def blog(request):
    return render(request, 'portafolio/blog.html')



def contacto(request):
    formulario = ContactoForm()

    if request.method == 'POST':
        formulario = ContactoForm(request.POST)
        if formulario.is_valid():
            nombre = formulario.cleaned_data['nombre']
            email = formulario.cleaned_data['email']
            mensaje = formulario.cleaned_data['mensaje']

            email_message = EmailMessage(
                subject=f"Mensaje de {nombre}",
                body=f"Correo: {email}\n\nMensaje:\n{mensaje}",
                from_email='tu_correo@dominio.com',
                to=['tu_correo@dominio.com'],
                reply_to=[email]
            )
            email_message.send()

            return render(request, 'portafolio/contacto.html', {
                'formulario': ContactoForm(),
                'exito': True
            })

    return render(request, 'portafolio/contacto.html', {'formulario': formulario})



def Entradablog(request):
    entradas = EntradaBlog.objects.order_by('-fecha')
    return render(request, 'portafolio/blog.html', {'entradas': entradas})



def perfil(request):
    perfil = Perfil.objects.first()
    testimonios = Testimonio.objects.order_by('-fecha')
    proyectos = Proyectos.objects.all()
    return render(request, 'portafolio/perfil.html', {
        'perfil': perfil,
        'testimonios': testimonios,
        'proyectos': proyectos
    })

from .models import Habilidad

def habilidades(request):
    lista_habilidades = Habilidad.objects.all()
    return render(request, 'core/habilidades.html', {'habilidades': lista_habilidades})



def nueva_entrada(request):
    if request.method == 'POST':
        form = EntradaBlogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog')  # Asegúrate de tener esta URL configurada
    else:
        form = EntradaBlogForm()
    return render(request, 'core/nueva_entrada.html', {'form': form})

@login_required
def nueva_entrada(request):
    if request.method == 'POST':
        form = EntradaBlogForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('portafolio:blog')