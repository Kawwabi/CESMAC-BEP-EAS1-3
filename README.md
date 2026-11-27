# CESMAC-BEP-EAS1-3

Repositório com as respostas para as 3 atividades do currículo escolar de **Programação Back-end** do CESMAC. Cada pasta corresponde a uma Experiência de Aprendizagem (EA).

## Estrutura

| Pasta | Conteúdo |
|-------|----------|
| [`1a-EA`](./1a-EA) | Sistema Django com modelos **Aluno** e **Curso**, cadastro no admin, URLs, views e templates para listagem. |
| [`2a-EA`](./2a-EA) | Continuação do sistema Django: modelo **Produto**, template base (`base.html`), formulário `ProdutoForm` e view `produto_new` para cadastro sem o Django Admin. |
| [`3a-EA`](./3a-EA) | Comparativo entre bancos de dados SQL e NoSQL, geração de JSON, API com Django Rest Framework e explicação sobre autenticação com JWT. |

## Como usar

Cada subpasta contém um projeto Django independente (exceto a 3a-EA, que é focada em documentação e exemplos de API).

### Pré-requisitos

- Python 3.8+ instalado
- pip (geralmente vem com o Python)

### Criando e ativando o ambiente virtual (venv)

Sempre crie um ambiente virtual antes de instalar dependências, para evitar conflitos de versões de pacotes.

#### Linux e macOS

```bash
cd 1a-EA/sistema_educacao
python3 -m venv --copies venv
source venv/bin/activate
pip install django
python manage.py migrate
python manage.py runserver
```

#### Windows (PowerShell)

```powershell
cd 1a-EA\sistema_educacao
python -m venv venv
venv\Scripts\Activate.ps1
pip install django
python manage.py migrate
python manage.py runserver
```

#### Windows (Prompt de Comando - CMD)

```cmd
cd 1a-EA\sistema_educacao
python -m venv venv
venv\Scripts\activate.bat
pip install django
python manage.py migrate
python manage.py runserver
```

Consulte o README de cada pasta para instruções detalhadas.