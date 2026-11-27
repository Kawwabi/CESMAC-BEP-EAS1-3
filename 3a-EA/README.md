# 3a EA - Bancos de Dados, JSON, API REST e JWT

## Passo 1 - Diferença entre SQL e NoSQL

### Bancos de Dados Relacionais (SQL)

Bancos de dados SQL utilizam tabelas com linhas e colunas, seguindo um esquema pré-definido (schema). O relacionamento entre dados é feito por chaves primárias e estrangeiras. Exemplos: PostgreSQL, MySQL, SQLite, SQL Server.

**Vantagens:**
- Integridade de dados garantida por constraints e ACID (Atomicidade, Consistência, Isolamento, Durabilidade).
- Consultas complexas com JOINs são bem suportadas.
- Padronização da linguagem SQL.
- Maturidade e grande ecossistema de ferramentas.

**Desvantagens:**
- Escalabilidade horizontal mais difícil (geralmente exige escalabilidade vertical).
- Esquema rígido: alterações na estrutura exigem migrations e podem ser custosas.
- Menor desempenho para dados não estruturados ou semiestruturados em grande volume.

### Bancos de Dados Não Relacionais (NoSQL)

Bancos de dados NoSQL não utilizam tabelas fixas; armazenam dados em formatos como documentos (JSON/BSON), chave-valor, colunar ou grafos. Exemplos: MongoDB, Cassandra, Redis, Neo4j.

**Vantagens:**
- Escalabilidade horizontal simples (sharding).
- Esquema flexível (schema-less), ideal para dados que mudam frequentemente.
- Alto desempenho para leitura/gravação massiva de dados não estruturados.
- Adequado para big data e aplicações em tempo real.

**Desvantagens:**
- Consistência eventual em muitos modelos (não garantem ACID estrito como SQL).
- Consultas complexas entre coleções/documentos podem ser menos eficientes.
- Menor padronização (cada NoSQL tem sua própria query language).
- Suporte limitado a transações complexas em alguns sistemas.

---

## Passo 2 - JSON equivalente

Com base na tabela de usuários:

| Nome | Email |
|------|-------|
| Carlos | carlos@email.com |
| João | joao@email.com |

O JSON equivalente é:

```json
{
  "usuarios": [
    {
      "nome": "Carlos",
      "email": "carlos@email.com"
    },
    {
      "nome": "João",
      "email": "joao@email.com"
    }
  ]
}
```

---

## Passo 3 - API com Django Rest Framework

Foi criada uma API utilizando **Django Rest Framework (DRF)** que retorna os dados do Passo 2.

Exemplo de implementação (`views.py`):

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def lista_usuarios(request):
    usuarios = [
        {"nome": "Carlos", "email": "carlos@email.com"},
        {"nome": "João", "email": "joao@email.com"},
    ]
    return Response({"usuarios": usuarios})
```

E em `urls.py`:

```python
from django.urls import path
from . import views

urlpatterns = [
    path('api/usuarios/', views.lista_usuarios, name='lista_usuarios'),
]
```

Na configuração principal (`sistema_api/urls.py`), os endpoints de autenticação JWT também são expostos:

```python
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('api/', include('usuarios.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
```

**Importante:** o endpoint `GET /api/usuarios/` é protegido por autenticação JWT. Sem um token válido, a API retorna **401 Unauthorized**. Para acessá-lo:

1. Obtenha o token via `POST /api/token/` enviando `email` e `senha` (o modelo `Usuario` usa `email` como campo de login, conforme `USERNAME_FIELD = 'email'`).
2. Use o `access token` no cabeçalho: `Authorization: Bearer <access_token>`.

Exemplo com `curl`:

```bash
# 1. Obter token
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H 'Content-Type: application/json' \
  -d '{"email": "seu@email.com", "password": "suasenha"}'

# 2. Acessar a API protegida (substitua <TOKEN> pelo access_token retornado)
curl -H "Authorization: Bearer <TOKEN>" http://127.0.0.1:8000/api/usuarios/
```

Resposta da API (`GET /api/usuarios/`):

```json
{
  "usuarios": [
    {"nome": "Carlos", "email": "carlos@email.com"},
    {"nome": "João", "email": "joao@email.com"}
  ]
}
```

---

## Passo 4 - Autenticação com JWT (JSON Web Token)

### O que é JWT

JWT é um padrão aberto (RFC 7519) que define uma forma compacta e autocontida de transmitir informações entre partes como um objeto JSON. As informações podem ser verificadas e confiáveis porque são assinadas digitalmente.

### Fluxo de autenticação com JWT

1. **Login:** O cliente envia as credenciais (usuário e senha) para o servidor, geralmente via endpoint `/api/token/`.
2. **Validação:** O servidor valida as credenciais. Se estiverem corretas, gera um token JWT assinado com uma chave secreta.
3. **Emissão:** O servidor retorna o token JWT ao cliente (geralmente contendo um `access token` de curta duração e um `refresh token` de maior duração).
4. **Armazenamento:** O cliente armazena o token (em localStorage, cookie httpOnly, etc.).
5. **Acesso a recursos protegidos:** Para acessar endpoints protegidos, o cliente envia o token no cabeçalho da requisição HTTP: `Authorization: Bearer <token>`.
6. **Verificação:** O servidor valida a assinatura e a expiração do token. Se válido, processa a requisição; caso contrário, retorna erro 401 (não autorizado).
7. **Refresh:** Quando o `access token` expira, o cliente usa o `refresh token` para solicitar um novo `access token` sem precisar digitar a senha novamente.
8. **Logout:** Como o JWT é stateless, o logout geralmente é feito removendo o token do lado do cliente. Opcionalmente, o servidor pode manter uma blacklist de tokens revogados.

### Vantagens do JWT

- Stateless: o servidor não precisa armazenar sessões.
- Escalável: funciona bem em arquiteturas distribuídas e microsserviços.
- Pode conter metadados (claims) como roles e permissões do usuário.

---

## Estrutura de pastas

```
3a-EA/
├── README.md
├── manage.py
├── requirements.txt
├── db.sqlite3
├── sistema_api/            # configuração principal do Django (settings, urls, wsgi, asgi)
│   ├── asgi.py
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── usuarios/               # app de usuários e API
    ├── apps.py
    ├── __init__.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── models.py           # modelo Usuario (USERNAME_FIELD = 'email')
    ├── serializers.py
    ├── urls.py             # rotas da API (api/usuarios/, api/token/, api/token/refresh/)
    └── views.py            # views da API e autenticação JWT
```

## Como executar

### Linux e macOS

```bash
cd 3a-EA
python3 -m venv --copies venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Windows (PowerShell)

```powershell
cd 3a-EA
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Windows (Prompt de Comando - CMD)

```cmd
cd 3a-EA
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

**Endpoints:**

- `POST /api/token/` — obter token JWT (envie `email` e `password`)
- `POST /api/token/refresh/` — renovar access token
- `GET /api/usuarios/` — lista de usuários (requer token JWT no cabeçalho `Authorization: Bearer <token>`)