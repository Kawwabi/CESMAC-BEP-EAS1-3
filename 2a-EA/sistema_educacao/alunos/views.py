from django.shortcuts import render, redirect
from .models import Aluno, Curso, Produto
from .forms import ProdutoForm


def home(request):
    """Página inicial com visão geral do sistema."""
    total_alunos = Aluno.objects.count()
    total_cursos = Curso.objects.count()
    total_produtos = Produto.objects.count()
    return render(request, 'alunos/home.html', {
        'total_alunos': total_alunos,
        'total_cursos': total_cursos,
        'total_produtos': total_produtos,
    })


def listar_alunos(request):
    alunos = Aluno.objects.all()
    return render(request, 'alunos/listar_alunos.html', {'alunos': alunos})


def listar_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'alunos/listar_cursos.html', {'cursos': cursos})


def produto_new(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('produto_new')
    else:
        form = ProdutoForm()
    return render(request, 'alunos/produto_form.html', {'form': form})