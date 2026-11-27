# 1a EA - Sistema de Gestão de Alunos e Cursos (Django)

## Objetivo

Desenvolver um sistema em Django para uma empresa do setor de educação manter o cadastro de seus alunos e cursos.

## Passo 1 - Modelo Aluno

Criado o modelo **Aluno** com os seguintes campos:
- `nome` (CharField)
- `sobrenome` (CharField)
- `email` (EmailField)

## Passo 2 - Modelo Curso

Criado o modelo **Curso** com os seguintes campos:
- `titulo` (CharField)
- `descricao` (TextField)

Relacionamento: um aluno pode estar matriculado em muitos cursos, e um curso pode ter muitos alunos (relacionamento N:M através de `ManyToManyField`).

## Passo 3 - Aluno: Admin, URL, View e Template

- **admin.py**: O modelo `Aluno` foi cadastrado no Django Admin para gerenciamento via interface administrativa.
- **urls.py**: Definida URL para exibir a lista de alunos cadastrados, além de uma página inicial (`/`) com dashboard.
- **views.py**: Views `home` (dashboard inicial), `listar_alunos` e `listar_cursos`.
- **Template**: Criados templates com design moderno e responsivo: `base.html`, `home.html`, `listar_alunos.html`, `listar_cursos.html`.

## Passo 4 - Curso: Admin, URL, View e Template

- **admin.py**: O modelo `Curso` foi cadastrado no Django Admin.
- **urls.py**: Definida URL para exibir a lista de cursos cadastrados.
- **views.py**: View `listar_cursos` que consulta todos os cursos no banco e renderiza o template.
- **Template**: Criado template `listar_cursos.html` para exibir os cursos em uma tabela estilizada.

## Estrutura de pastas

```
1a-EA/
├── README.md
└── sistema_educacao/
    ├── manage.py
    ├── sistema_educacao/   # settings, urls principais
    └── alunos/             # app com modelos, views, urls, admin, templates
        ├── models.py       # Aluno, Curso
        ├── admin.py
        ├── views.py        # home, listar_alunos, listar_cursos
        ├── urls.py
        ├── apps.py
        ├── migrations/
        └── templates/alunos/
            ├── base.html
            ├── home.html
            ├── listar_alunos.html
            └── listar_cursos.html
```

## Como executar

### Linux e macOS

```bash
cd 1a-EA/sistema_educacao
python3 -m venv --copies venv
source venv/bin/activate
pip install django
python manage.py migrate
python manage.py createsuperuser  # opcional, para acessar o admin
python manage.py runserver
```

### Windows (PowerShell)

```powershell
cd 1a-EA\sistema_educacao
python -m venv venv
venv\Scripts\Activate.ps1
pip install django
python manage.py migrate
python manage.py createsuperuser  # opcional, para acessar o admin
python manage.py runserver
```

### Windows (Prompt de Comando - CMD)

```cmd
cd 1a-EA\sistema_educacao
python -m venv venv
venv\Scripts\activate.bat
pip install django
python manage.py migrate
python manage.py createsuperuser  # opcional, para acessar o admin
python manage.py runserver
```

Acesse:
- Raiz (`/`): Dashboard com estatísticas do sistema
- Alunos: `http://127.0.0.1:8000/alunos/`
- Cursos: `http://127.0.0.1:8000/cursos/`
- Admin: `http://127.0.0.1:8000/admin/`