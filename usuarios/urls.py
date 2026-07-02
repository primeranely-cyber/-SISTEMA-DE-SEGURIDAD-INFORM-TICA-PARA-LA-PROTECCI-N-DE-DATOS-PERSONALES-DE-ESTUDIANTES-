from django.urls import path

from . import views

urlpatterns=[

path('',views.login,name='login'),

path('dashboard/',views.dashboard,name='dashboard'),

path('usuarios/',views.lista_usuarios,name='usuarios'),

path('usuarios/nuevo/',views.nuevo_usuario,name='nuevo_usuario'),

path('usuarios/editar/<int:id>/',views.editar_usuario,name='editar_usuario'),

path('usuarios/eliminar/<int:id>/',views.eliminar_usuario,name='eliminar_usuario'),

path('reportes/', views.reporte, name='reportes'),

]