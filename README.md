# Gestão de Projetos (API REST)

Projeto back-end desenvolvido por Rebeca Mendonça como teste de nível, com revisão e correção de Iasmin Borba. A API gerencia projetos, financiadores, áreas tecnológicas e colaboradores, utilizando Django e Django REST Framework.

## Stack utilizada

- Python 3
- Django
- Django REST Framework
- drf-spectacular (Swagger)
- SQLite3

## Estrutura de pastas

```text
provaback-end/
├── core/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializer.py
│   ├── urls.py
│   └── views.py
├── setup/
│   ├── settings.py
│   └── urls.py
├── db.sqlite3
├── manage.py
├── README.md
└── requirements.txt
```

## Modelo de dados
O banco já está configurado com SQLite3 (db.sqlite3) e segue o MER com 4 tabelas:

Financiador: id_financiador (PK), financiador
AreaTecnologica: id_area_tecnologica (PK), area_tecnologica
Colaborador: id_colaborador (PK), nome, cpf (único, 11 dígitos), dt_nascimento
Projeto: id_projeto (PK), projeto, coordenador, ativo, inicio_vigencia, fim_vigencia, valor, qtd_membros, financiador (FK), area_tecnologica (FK) e equipe (ManyToMany com Colaborador)

O campo qtd_membros é somente leitura e o próprio back-end atualiza o valor sempre que um projeto é criado ou editado.

## Como rodar localmente
### 1. Clone o repositório e entre na pasta:

Bash
git clone [https://github.com/rebeca-mendonca/provaback-end.git](https://github.com/rebeca-mendonca/provaback-end.git)
cd provaback-end

### 2. Crie e ative o ambiente virtual:

Bash
python -m venv venv
Windows (PowerShell/CMD): venv\Scripts\activate
Windows (Git Bash): source venv/Scripts/activate
Linux/macOS: source venv/bin/activate

### 3. Instale as dependências:

Bash
pip install -r requirements.txt
### 4. Migrations: como o db.sqlite3 já está no repositório, não precisa configurar banco externo. Se quiser garantir que tudo está atualizado:

Bash
python manage.py migrate
### 5.Suba o servidor:

Bash
python manage.py runserver

## Endpoints
Com o servidor rodando em http://127.0.0.1:8000:

Raiz (/): redireciona para /api/docs/
Documentação (Swagger): /api/docs/
Django Admin: /admin/
Financiadores: /api/financiadores/
Áreas Tecnológicas: /api/areas-tecnologicas/
Colaboradores: /api/colaboradores/
Projetos: /api/projetos/
Inativar projeto: POST /api/projetos/{id}/inativar/

Nas listagens dá para usar busca (?search=) e ordenação (?ordering=).

## Django Admin
Para acessar o Django Admin (`/admin/`), caso queira criar um usuário local:

bash
python manage.py createsuperuser
(No Git Bash, use winpty python manage.py createsuperuser.)
