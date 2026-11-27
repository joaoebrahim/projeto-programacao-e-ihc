---
name: flask-auth-sessions
description: Implementar ou revisar cadastro, login, logout e páginas protegidas no Flask usando session + cookie assinado, hash de senha e token CSRF. Use ao mexer em autenticação, autorização (dono dos dados), cookies ou quando o usuário pedir para explicar sessions e cookies.
---

# Autenticação com session + cookie no Flask

Referência completa e explicação para a turma: `docs/autenticacao-sessions-cookies.md`.

## Quando usar

- Criar uma nova página que só o usuário logado pode ver.
- Criar um novo formulário POST.
- Revisar segurança do login ou explicar como a sessão funciona.

## Receita

### 1. Configuração (já existe em `main.py`)

```python
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = os.getenv('FLASK_ENV_PRODUCAO') == '1'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=1)
```

### 2. Cadastro

- `generate_password_hash(senha)` → coluna `senha_hash`.
- E-mail em minúsculas e `UNIQUE`; capturar `sqlite3.IntegrityError`.
- Validar: obrigatórios, formato de e-mail, senha ≥ 6, senha == confirmação.

### 3. Login

```python
if usuario is None or not check_password_hash(usuario['senha_hash'], senha):
    erro = 'E-mail ou senha incorretos.'      # mensagem genérica
session.clear()
session.permanent = True
session['usuario'] = {'id': ..., 'nome': ..., 'email': ...}   # nada sensível
```

### 4. Página protegida

```python
@app.get('/nova-pagina')
@login_obrigatorio
def nova_pagina():
    dados = get_db().execute('SELECT * FROM tabela WHERE usuario_id = ?',
                             (usuario_logado()['id'],)).fetchall()
```

### 5. Formulário POST

```html
<form method="post" action="{{ url_for('nova_pagina_enviar') }}">
    <input type="hidden" name="csrf" value="{{ csrf_token() }}">
```

### 6. Logout

Sempre POST com CSRF → `session.clear()` → `redirect`.

## Checklist de revisão

- [ ] Senha nunca aparece em log, sessão, banco (só hash) ou template.
- [ ] Toda rota que mostra/altera dado do aluno tem `@login_obrigatorio`.
- [ ] Toda consulta filtra por `usuario_id` da sessão; id de outro usuário → 404.
- [ ] Todo `<form method="post">` tem o campo `csrf`.
- [ ] Redirecionamento pós-login só aceita caminho interno (`/…`, não `//…`).
- [ ] `SECRET_KEY` vem do `.env` e o `.env` está no `.gitignore`.
- [ ] Cookie com `HttpOnly` e `SameSite=Lax` (conferir no F12 → Application → Cookies).

## Teste rápido

```python
c = app.test_client()
assert c.get('/painel').status_code == 302            # sem login → /entrar
# depois do login, o Set-Cookie deve ter HttpOnly e SameSite=Lax
```
