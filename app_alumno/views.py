from django.shortcuts import render, redirect, get_object_or_404
from .models import Alumno

# Listar estudiantes
def index(request):
    alumnos = Alumno.objects.all()
    return render(request, 'ver_estudiantes.html', {'alumnos': alumnos})

# Ver estudiante (opcional, puedes usarlo si quieres detalle)
def ver_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    return render(request, 'ver_estudiantes.html', {'alumnos': alumno})

# Agregar estudiante
def agregar_alumno(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellidos = request.POST['apellidos']
        email = request.POST['email']
        telefono = request.POST['telefono']
        Alumno.objects.create(nombre=nombre, apellidos=apellidos, email=email, telefono=telefono)
        return redirect('inicio')
    return render(request, 'agregar_estudiantes.html')

# Editar estudiante
def editar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    if request.method == 'POST':
        alumno.nombre = request.POST['nombre']
        alumno.apellidos = request.POST['apellidos']
        alumno.email = request.POST['email']
        alumno.telefono = request.POST['telefono']
        alumno.save()
        return redirect('inicio')
    return render(request, 'editar_estudiantes.html', {'alumno': alumno})

# Borrar estudiante
def borrar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    if request.method == 'POST':
        alumno.delete()
        return redirect('inicio')
    return render(request, 'borrar_estudiantes.html', {'alumno': alumno})
