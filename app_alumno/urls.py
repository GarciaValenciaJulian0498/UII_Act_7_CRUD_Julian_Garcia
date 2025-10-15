from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='inicio'),
    path('<int:id>', views.ver_alumno, name='ver_alumno'),
    path('agregar/', views.agregar_alumno, name='agregar_alumno'),
    path('editar/<int:id>/', views.editar_alumno, name='editar_alumno'),
    path('borrar/<int:id>/', views.borrar_alumno, name='borrar_alumno'),
]
