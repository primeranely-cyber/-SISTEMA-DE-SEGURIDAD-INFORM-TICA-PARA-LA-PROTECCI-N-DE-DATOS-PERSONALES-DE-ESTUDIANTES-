from django.shortcuts import render, redirect, get_object_or_404

from .models import Usuario
from estudiantes.models import Estudiante
from .forms import UsuarioForm

def login(request):

    if request.method == "POST":
        return redirect("dashboard")

    return render(request, "login.html")


from estudiantes.models import Estudiante

from usuarios.models import Usuario
from estudiantes.models import Estudiante

def dashboard(request):

    context = {

        'total_usuarios': Usuario.objects.count(),

        'total_estudiantes': Estudiante.objects.count()

    }

    return render(

        request,

        'dashboard.html',

        context

    )

def lista_usuarios(request):

    buscar = request.GET.get("buscar", "")

    if buscar:
        datos = Usuario.objects.filter(nombre__icontains=buscar)
    else:
        datos = Usuario.objects.all()

    return render(
        request,
        "usuarios/lista.html",
        {
            "datos": datos,
            "buscar": buscar
        }
    )


def nuevo_usuario(request):

    if request.method == "POST":

        formulario = UsuarioForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect("usuarios")

    else:

        formulario = UsuarioForm()

    return render(request,
                  "usuarios/formulario.html",
                  {"formulario": formulario})


def editar_usuario(request,id):

    usuario = get_object_or_404(Usuario,id=id)

    if request.method=="POST":

        formulario=UsuarioForm(request.POST,
                               instance=usuario)

        if formulario.is_valid():

            formulario.save()

            return redirect("usuarios")

    else:

        formulario=UsuarioForm(instance=usuario)

    return render(request,
                  "usuarios/formulario.html",
                  {"formulario":formulario})


def eliminar_usuario(request,id):

    usuario=get_object_or_404(Usuario,id=id)

    usuario.delete()

    return redirect("usuarios")

def reporte(request):

    from .models import Usuario
    from estudiantes.models import Estudiante

    context = {

        "usuarios": Usuario.objects.count(),

        "estudiantes": Estudiante.objects.count()

    }

    return render(
        request,
        "reportes/reporte.html",
        context
    )