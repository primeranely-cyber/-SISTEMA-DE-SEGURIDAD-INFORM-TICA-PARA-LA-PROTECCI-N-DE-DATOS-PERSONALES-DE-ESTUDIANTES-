import os
import random
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from estudiantes.models import Estudiante

nombres = [
    "Juan","María","Pedro","Ana","Luis","Carlos","José","Laura","Miguel","Sofía",
    "Andrés","Daniel","Paola","Camila","Jorge","Fernanda","Marco","Lucía","Kevin","Valeria",
    "Gabriel","Andrea","Diego","Natalia","Mateo","Diana","Cristian","Roxana","Bruno","Karen"
]

apellidos = [
    "Calle","Mamani","Quispe","Apaza","Flores","Rojas","Choque","Vargas","Suárez","Pérez",
    "López","Rivera","Mendoza","Aguilar","Castro","Sánchez","Molina","Torrez","Gómez","Ramos"
]

carreras = [
    "Ingeniería de Sistemas",
    "Contaduría Pública",
    "Administración de Empresas",
    "Derecho",
    "Ingeniería Civil",
    "Arquitectura",
    "Enfermería",
    "Medicina"
]

for i in range(1,201):

    Estudiante.objects.create(

        nombre=random.choice(nombres),

        apellido=random.choice(apellidos),

        ci=str(8000000+i),

        carrera=random.choice(carreras),

        telefono=str(70000000+i),

        correo=f"estudiante{i}"

    )

print("====================================")
print("200 ESTUDIANTES REGISTRADOS")
print("====================================")