# GEMINI.md

## Project Context
StudyPlan: aplicação web educacional em Flask para alunos de Sistemas de Informação do CESMAC (Laboratório de Programação III + IHC). Usa Jinja2 para os templates, Bootstrap 5 no visual e SQLite para os dados. Instruções completas em `AGENTS.md`.

## Standards
- Python 3.12+, Flask 3 com `@app.get` / `@app.post`.
- Jinja2 para renderizar as páginas no servidor (`templates/`).
- SQLite com o módulo nativo `sqlite3`.
- Textos da interface em português do Brasil.

## Constraints
- Manter o código simples e acessível para alunos; não complicar.
- Não usar ORM, TypeScript ou frameworks de SPA (React, Vue, Next.js etc.).
- Separar lógica do servidor (`main.py`), templates (`templates/`) e arquivos estáticos (`static/`).
- Seguir as regras em `.agents/rules/` e as skills em `.agents/skills/`.
