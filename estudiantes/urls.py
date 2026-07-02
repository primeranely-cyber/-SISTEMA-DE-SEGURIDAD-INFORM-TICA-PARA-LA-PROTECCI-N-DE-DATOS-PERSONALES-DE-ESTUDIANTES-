from django.urls import path

from . import views

urlpatterns=[

path('',views.lista_estudiantes,name='estudiantes'),

path('nuevo/',views.nuevo_estudiante,name='nuevo_estudiante'),

path('editar/<int:id>/',views.editar_estudiante,name='editar_estudiante'),

path('eliminar/<int:id>/',views.eliminar_estudiante,name='eliminar_estudiante'),

path('excel/', views.exportar_excel, name='excel_estudiantes'),

]