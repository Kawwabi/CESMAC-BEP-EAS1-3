# 2a EA - Cadastro de Produtos sem o Django Admin

## Objetivo

Dar continuidade ao sistema Django desenvolvido na 1a EA, adicionando a capacidade de cadastrar produtos sem depender do Django Admin.

## Passo 1 - Modelo Produto

Criado o modelo **Produto** em `models.py` com os seguintes atributos:
- `nome` (CharField)
- `descricao` (TextField)
- `preco` (DecimalField)
- `validade` (DateField)

## Passo 2 - Template base (`base.html`)

Criado o template geral `base.html` contendo um bloco chamado **content** (`{% block content %}{% endblock %}`), que será estendido pelos outros templates do sistema. O design utiliza a cor accent `#ff7001`, navbar fixa, cards de estatística, tabelas estilizadas e formulários modernos.

## Passo 3 - Formulário ProdutoForm

Criado o formulário **ProdutoForm** em `forms.py`, baseado no modelo `Produto`, contendo todos os seus respectivos campos (nome, descrição, preço, validade).

## Passo 4 - View `produto_new`

Criada em `views.py` a view (função) `produto_new(request)` que:
- Carrega o `ProdutoForm`;
- Processa o POST do formulário;
- Valida e insere as informações no banco de dados;
- Redireciona ou renderiza o template de formulário de produto.

## Estrutura de pastas

```
2a-EA/
├── README.md
└── sistema_educacao/
    ├── manage.py
    ├── sistema_educacao/   # settings, urls principais
    └── alunos/             # app com modelos, views, urls, admin, forms, templates
        ├── models.py       # Aluno, Curso, Produto
        ├── admin.py
        ├── views.py        # home, listar_alunos, listar_cursos, produto_new
        ├── urls.py
        ├── forms.py        # ProdutoForm
        ├── apps.py
        ├── migrations/
        └── templates/alunos/
            ├── base.html
            ├── home.html
            ├── listar_alunos.html
            ├── listar_cursos.html
            └── produto_form.html
```

## Como executar

### Linux e macOS

```bash
cd 2a-EA/sistema_educacao
python3 -m venv --copies venv
source venv/bin/activate
pip install django
python manage.py migrate
python manage.py createsuperuser  # opcional
python manage.py runserver
```

### Windows (PowerShell)

```powershell
cd 2a-EA\sistema_educacao
python -m venv venv
venv\Scripts\Activate.ps1
pip install django
python manage.py migrate
python manage.py createsuperuser  # opcional
python manage.py runserver
```

### Windows (Prompt de Comando - CMD)

```cmd
cd 2a-EA\sistema_educacao
python -m venv venv
venv\Scripts\activate.bat
pip install django
python manage.py migrate
python manage.py createsuperuser  # opcional
python manage.py runserver
```

Acesse:
- Raiz (`/`): Dashboard com estatísticas do sistema
- Alunos: `http://127.0.0.1:8000/alunos/`
- Cursos: `http://127.0.0.1:8000/cursos/`
- Novo Produto: `http://127.0.0.1:8000/produto/novo/`
- Admin: `http://127.0.0.1:8000/admin/`