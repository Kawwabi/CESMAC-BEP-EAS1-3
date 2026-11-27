from django.shortcuts import render
from .models import Aluno, Curso


def home(request):
    """Página inicial com visão geral do sistema."""
    total_alunos = Aluno.objects.count()
    total_cursos = Curso.objects.count()
    return render(request, 'alunos/home.html', {
        'total_alunos': total_alunos,
        'total_cursos': total_cursos,
    })


def listar_alunos(request):
    alunos = Aluno.objects.all()
    return render(request, 'alunos/listar_alunos.html', {'alunos': alunos})


def listar_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'alunos/listar_cursos.html', {'cursos': cursos})