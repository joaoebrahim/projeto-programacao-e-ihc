---
description: Convenções do servidor Flask, rotas, banco e segurança no main.py.
globs: main.py
alwaysApply: false
---

# Flask (`main.py`)

- **Ordem do arquivo:** configuração → banco (`get_db`, `init_db`) → funções de apoio → rotas públicas → autenticação → matérias → estudos → painel → páginas de erro. Manter os blocos com o comentário de seção.
- **Rotas:** usar `@app.get` e `@app.post` separados (uma função para mostrar o formulário, outra para receber). Nomes de função em português e no padrão `recurso_acao` (`materia_editar`, `materia_editar_enviar`).
- **Banco:** abrir conexão com `get_db()` (uma por requisição, fechada no `teardown_appcontext`). SQL sempre com parâmetros `?` — **nunca** montar SQL com f-string ou `+`. Chamar `db.commit()` depois de INSERT/UPDATE/DELETE.
- **Usuários:** guardar só `generate_password_hash(senha)`; conferir com `check_password_hash`. Tratar `sqlite3.IntegrityError` para e-mail repetido.
- **Sessão:** guardar em `session['usuario']` apenas `id`, `nome` e `email`. Nunca senha, hash ou dado sensível (o cookie do Flask pode ser lido).
- **Páginas do aluno:** decorar com `@login_obrigatorio`. Toda consulta de dados do aluno filtra por `usuario_id = usuario_logado()['id']`; registro de outro usuário → `abort(404)`.
- **POST que altera dados:** validar **no servidor** (nunca confiar só no HTML), devolver o template com `erro` e status 400 quando inválido, e usar `redirect` + `flash` quando der certo (padrão Post/Redirect/Get).
- **CSRF:** todo formulário POST precisa do campo `csrf`; não remover o `@app.before_request conferir_csrf`.
- **Erros:** `abort(404)` / `abort(400, 'mensagem')` usam `templates/erro.html`. Não mostrar stack trace ao usuário.
- **Configuração:** segredos e caminhos vêm de `os.getenv` (arquivo `.env`); novos valores devem ser adicionados também em `.env.example`.
