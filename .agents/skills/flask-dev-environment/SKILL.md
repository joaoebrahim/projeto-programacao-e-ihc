---
name: flask-dev-environment
description: Subir e validar o ambiente local do StudyPlan (venv, requirements, .env, SQLite). Use ao rodar o projeto, depurar erro de inicialização ou de banco, ou orientar o setup de desenvolvimento.
---

# Ambiente de desenvolvimento — StudyPlan (Flask)

## Pré-requisitos

- Python 3.12 ou mais novo (`python --version`)
- Git

## Passos (Windows)

1. Na raiz do repositório, criar e ativar o ambiente virtual:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
   (Linux/Mac: `source .venv/bin/activate`)
2. Instalar as dependências: `pip install -r requirements.txt`
3. Copiar `.env.example` para `.env` (`copy .env.example .env`) e trocar a `SECRET_KEY`:
   `python -c "import secrets; print(secrets.token_hex(32))"`
4. Subir o servidor: `flask --app main run --debug` → porta **5000** com recarregamento automático.
5. Abrir `http://127.0.0.1:5000` e entrar com a conta de demonstração `demo@studyplan.com` / `demo123`.

## Banco SQLite

- O arquivo `studyplan.db` é criado sozinho por `init_db()` quando o servidor sobe (tabelas `usuarios`, `materias`, `estudos` + conta demo).
- Para ver os dados: `python -c "import sqlite3; print(sqlite3.connect('studyplan.db').execute('select id, nome, email from usuarios').fetchall())"` ou a extensão **SQLite Viewer** do VS Code.
- Para começar do zero: parar o servidor e apagar `studyplan.db`.
- O `.db` está no `.gitignore` — não versionar.

## Falhas comuns

| Sintoma | Causa provável | Solução |
|---------|----------------|---------|
| `ModuleNotFoundError: flask` | venv não ativado | Ativar `.venv` e rodar `pip install -r requirements.txt` |
| `Could not locate a Flask application` | rodou fora da raiz | `cd` para a pasta do projeto e usar `--app main` |
| Erro 400 "Formulário expirado" | `SECRET_KEY` mudou ou cookie apagado | Recarregar a página do formulário e enviar de novo |
| Página sem estilo | sem internet (Bootstrap vem do CDN) | Conectar à internet |
| `sqlite3.OperationalError: no such column` | banco antigo de outra versão | Apagar `studyplan.db` e subir de novo |
| Login some ao reiniciar | `SECRET_KEY` não está no `.env` | Definir uma chave fixa no `.env` |

## Documentação

- Produto: `docs/prd/` · Autenticação: `docs/autenticacao-sessions-cookies.md` · IHC: `docs/ihc/`
