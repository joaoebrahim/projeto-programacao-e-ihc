---
description: Stack e objetivos do StudyPlan (Flask, Jinja2, Bootstrap 5, SQLite). Use em qualquer mudança no repositório.
alwaysApply: true
---

# StudyPlan — contexto do projeto

- **Stack:** Python 3.12+, **Flask 3**, templates **Jinja2** (`templates/`), **Bootstrap 5** + Bootstrap Icons pelo CDN, **SQLite** com o módulo nativo `sqlite3` (sem ORM), **Werkzeug** para hash de senha, **python-dotenv** para configuração.
- **Escopo do produto:** requisitos, prioridades e status estão em `docs/prd/` (autenticação, perfil, matérias, estudos, painel).
- **Autenticação:** `session` do Flask (cookie assinado). Explicação em `docs/autenticacao-sessions-cookies.md`.
- **Idioma da interface:** tudo que o usuário vê em **português do Brasil**, frases curtas e diretas.
- **Catálogo:** sugestões de matérias em `catalogo.py` (dicionário área → lista). Para incluir uma matéria, acrescente o nome na área certa; o aluno também pode digitar qualquer nome.
- **Dados:** tabelas `usuarios` (e-mail `UNIQUE`), `materias` e `estudos`, criadas por `init_db()` em `main.py`. Banco em `DATABASE` (padrão `studyplan.db`), `SECRET_KEY` no `.env` (ver `.env.example`).
- **Estático:** CSS em `static/css/style.css`, JS em `static/js/script.js`, imagens em `static/img/`. Não colocar estilos grandes inline nos templates.
- **IHC:** documentação de usabilidade em `docs/ihc/`. Mudança de interface que afete o fluxo testado deve ser anotada lá.

Não introduzir outro framework (Django, FastAPI, React, Vue), ORM (SQLAlchemy) ou framework CSS **salvo pedido explícito** — manter o padrão do material de aula: código simples para alunos do 3º período.
