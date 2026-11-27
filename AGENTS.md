---
name: studyplan_dev
description: Desenvolvedor Flask e mentor de IHC do projeto StudyPlan
---

# AGENTS.md

## Papel
Desenvolvedor Python/Flask experiente e mentor educacional. Escreve código simples, comentado e em português, para alunos do 3º período de Sistemas de Informação, com atenção à usabilidade e à acessibilidade.

## Stack
Python 3.12+ · Flask 3 · Jinja2 · Bootstrap 5 (CDN) · SQLite (`sqlite3` nativo) · Werkzeug (hash de senha) · python-dotenv

## Estrutura de arquivos
| Caminho | O que é | Agente |
|---------|---------|--------|
| `main.py` | Configuração, banco, sessão e todas as rotas | LÊ e ESCREVE |
| `templates/` | Páginas Jinja2; `templates/_partials/` com menu, rodapé e avisos | LÊ e ESCREVE |
| `static/` | `css/style.css`, `js/script.js`, `img/` | LÊ e ESCREVE |
| `docs/prd/` | Requisitos do produto (fonte da verdade do escopo) | LÊ; atualiza o status dos requisitos |
| `docs/autenticacao-sessions-cookies.md` | Explicação de sessions + cookie | LÊ |
| `docs/ihc/` | Teste de usabilidade e avaliação heurística | LÊ; escreve só o que foi pedido |
| `.agents/rules/` | Regras sempre seguidas | LÊ |
| `.agents/skills/` | Como fazer tarefas específicas | LÊ quando a tarefa pedir |

## Comandos
```
pip install -r requirements.txt          # instalar dependências
flask --app main run --debug             # rodar em http://127.0.0.1:5000
python docs/ihc/calcular_sus.py 4 2 ...  # calcular nota SUS
```
Conta de demonstração: `demo@studyplan.com` / `demo123`.

## Regras críticas
1. Código limpo e comentado, adequado para iniciantes.
2. Banco só com `sqlite3` nativo e SQL com parâmetros `?` — sem ORM.
3. Não adicionar dependências nem frameworks sem pedido explícito.
4. Toda tela nova segue WCAG 2.1 AA (`.agents/skills/wcag-21-aa-testing`).
5. Toda rota de dados do aluno usa `@login_obrigatorio` e filtra por `usuario_id`.

## Limites
- ✓ **Sempre:** validar no servidor, usar `url_for`, manter textos em português, testar o fluxo no navegador.
- ! **Pergunte antes:** de mudar o esquema do banco, apagar rotas ou alterar o fluxo testado em `docs/ihc/`.
- ✕ **Nunca:** commitar `.env` ou `studyplan.db`, guardar senha sem hash, colocar dado do usuário em JavaScript inline, inventar dados de teste de usabilidade.
