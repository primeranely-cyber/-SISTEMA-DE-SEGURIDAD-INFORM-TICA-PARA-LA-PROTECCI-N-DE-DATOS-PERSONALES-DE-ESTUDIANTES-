from django.http import HttpResponse
from openpyxl import Workbook
from django.contrib import messages

from django.shortcuts import render,redirect,get_object_or_404

from .models import Estudiante

from .forms import EstudianteForm


def lista_estudiantes(request):

    buscar = request.GET.get("buscar", "")

    if buscar:
        datos = Estudiante.objects.filter(nombre__icontains=buscar)
    else:
        datos = Estudiante.objects.all()

    return render(
        request,
        "estudiantes/lista.html",
        {
            "datos": datos,
            "buscar": buscar
        }
    )


def nuevo_estudiante(request):

    if request.method == "POST":

        formulario = EstudianteForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            messages.success(
                request,
                "Estudiante registrado correctamente."
            )

            return redirect("estudiantes")

        else:

            print("ERRORES DEL FORMULARIO:")
            print(formulario.errors)

    else:

        formulario = EstudianteForm()

    return render(
        request,
        "estudiantes/formulario.html",
        {"formulario": formulario}
    )

def editar_estudiante(request,id):

    estudiante=get_object_or_404(Estudiante,id=id)

    if request.method=="POST":

        formulario=EstudianteForm(request.POST,
                                  instance=estudiante)

        if formulario.is_valid():

            formulario.save()
            messages.success(
    request,
    "Estudiante actualizado correctamente."
)

            return redirect('estudiantes')

    else:

        formulario=EstudianteForm(instance=estudiante)

    return render(request,
                  'estudiantes/formulario.html',
                  {'formulario':formulario})


def eliminar_estudiante(request,id):

    estudiante=get_object_or_404(Estudiante,id=id)

    estudiante.delete()
    messages.success(
    request,
    "Estudiante eliminado correctamente."
)

    return redirect('estudiantes')
def exportar_excel(request):

    wb = Workbook()

    ws = wb.active

    ws.title = "Estudiantes"

    ws.append([
        "ID",
        "Nombre",
        "Apellido",
        "CI",
        "Carrera",
        "Teléfono",
        "Correo"
    ])

    estudiantes = Estudiante.objects.all()

    for e in estudiantes:

        ws.append([
            e.id,
            e.nombre,
            e.apellido,
            e.ci,
            e.carrera,
            e.telefono,
            e.correo
        ])

    respuesta = HttpResponse(
        content_type="application/ms-excel"
    )

    respuesta["Content-Disposition"] = 'attachment; filename="Estudiantes.xlsx"'

    wb.save(respuesta)

    return respuesta