# Autenticação no StudyPlan: sessions + cookie

Este documento explica como o StudyPlan sabe **quem está logado** de uma página para a outra, usando **sessão** e **cookie**, e onde isso está no código (`main.py`).

---

## 1. O problema: o HTTP não tem memória

O HTTP é um protocolo **sem estado** (*stateless*). Cada requisição chega ao servidor sozinha, sem nenhuma lembrança da anterior. Se o aluno fez login em `POST /entrar` e depois abre `GET /painel`, o servidor, por padrão, **não sabe** que é a mesma pessoa.

Para resolver isso existem duas peças que trabalham juntas:

| Peça | Onde fica | Para que serve |
|------|-----------|----------------|
| **Cookie** | No navegador | Um pequeno texto que o servidor manda uma vez (`Set-Cookie`) e o navegador **devolve sozinho** em toda requisição seguinte (`Cookie`). |
| **Sessão** | Dados que o servidor quer lembrar | Ex.: "este navegador é do usuário 2, Ana Souza". A sessão viaja/é encontrada **por meio do cookie**. |

---

## 2. O caminho completo, passo a passo

```
 Navegador                                         Servidor Flask
    |                                                    |
    |  1. POST /entrar  (email + senha + csrf)           |
    |--------------------------------------------------->|
    |                         2. busca o usuário no banco |
    |                         3. check_password_hash()    |
    |                         4. session['usuario'] = {…} |
    |  5. 302 Redirect /painel                           |
    |     Set-Cookie: studyplan_sessao=.eJwN…; HttpOnly;  |
    |                 SameSite=Lax; Expires=+1 dia        |
    |<---------------------------------------------------|
    |                                                    |
    |  6. GET /painel                                    |
    |     Cookie: studyplan_sessao=.eJwN…                 |
    |--------------------------------------------------->|
    |                 7. Flask confere a assinatura e     |
    |                    recria o objeto session          |
    |                 8. login_obrigatorio vê o usuário   |
    |  9. 200 OK  (painel da Ana)                        |
    |<---------------------------------------------------|
    |                                                    |
    | 10. POST /sair                                     |
    |--------------------------------------------------->|
    |                 11. session.clear()                 |
    | 12. Set-Cookie: studyplan_sessao=; Expires=passado  |
    |<---------------------------------------------------|
```

### No código

**Login** (`entrar_enviar` em `main.py`):

```python
usuario = get_db().execute('SELECT * FROM usuarios WHERE email = ?', (email,)).fetchone()

if usuario is None or not check_password_hash(usuario['senha_hash'], senha):
    return render_template("entrar.html", erro='E-mail ou senha incorretos.', ...), 401

session.clear()                 # descarta qualquer sessão antiga (evita "fixação de sessão")
session.permanent = True        # usa a validade de 1 dia
session['usuario'] = {'id': usuario['id'], 'nome': usuario['nome'], 'email': usuario['email']}
```

**Depois do cadastro** o aluno já fica logado: `cadastro_enviar` chama a mesma função `iniciar_sessao()` usada no login, que faz `session.clear()`, `session.permanent = True` e grava o usuário. O botão **Ver um exemplo pronto** do Início (`POST /demo`) também usa essa função para entrar na conta de demonstração.

**Proteger páginas** (decorador `login_obrigatorio`, equivalente ao `requireAuth` do exemplo em Express):

```python
def login_obrigatorio(rota):
    @wraps(rota)
    def verificar(*args, **kwargs):
        if usuario_logado() is None:
            return redirect(url_for('entrar', proximo=request.path))
        return rota(*args, **kwargs)
    return verificar

@app.get("/painel")
@login_obrigatorio
def painel(): ...
```

**Sair** (`sair`):

```python
@app.post("/sair")
def sair():
    session.clear()
    return redirect(url_for('home'))
```

> "Sair" é um **POST** (com token CSRF), não um link GET. Assim outro site não consegue deslogar o aluno só colocando uma imagem com `src="/sair"`.

---

## 3. Onde a sessão fica guardada? (Flask × Express)

Existem dois jeitos de guardar a sessão. O exemplo do professor (Express) usa um, o Flask usa o outro por padrão:

| | **Express + express-session + connect-mongo** (exemplo da aula) | **Flask** (StudyPlan) |
|---|---|---|
| O que vai no cookie | Só um **ID aleatório** da sessão (`connect.sid=s%3Aabc…`) | **Os próprios dados** da sessão, em JSON compactado e **assinado** |
| Onde ficam os dados | No servidor (coleção `sessions` do MongoDB) | No navegador, dentro do cookie |
| Como o servidor confia | Procura o ID no banco | Confere a **assinatura** feita com a `SECRET_KEY` |
| Logout | Apaga a sessão no banco | Manda um cookie vazio/expirado |
| Vantagem | Dá para guardar muita coisa e derrubar sessões pelo servidor | Não precisa de banco nem de tabela de sessões |
| Cuidado | Precisa do banco de sessões funcionando | Cookie tem limite de ~4 KB e **qualquer um pode ler** o conteúdo |

### Prova: o cookie do Flask é legível, mas não alterável

O cookie real gerado no teste do login foi:

```
studyplan_sessao=.eJwNjMEKwjAQBX8lvpNC9NBjTuoveJRSlnbFQLMr2aaIIf9uTnOYYSqm10r2ZkN4VritA1ZmNlN43Dmd9yiLHunk3U3ogLGNHtOHcyJh6f2WC3sUK5SjIlRworgigISu38usqY_igjB4iCbupo_cQ8uP0Nof668qYw.awmzaw.4nBSwDqZmRsV-vx4cdFgx7sKe3I
```

Ele tem três partes separadas por ponto: **dados** (base64, compactado porque começa com `.`), **data de criação** e **assinatura**. Decodificando só a primeira parte (sem precisar da chave):

```python
import base64, json, zlib
dados = "eJwNjMEKwjAQBX8l...yYw"            # 1ª parte do cookie
dados += "=" * (-len(dados) % 4)
print(json.loads(zlib.decompress(base64.urlsafe_b64decode(dados))))
```

Resultado:

```json
{
  "_flashes": [{" t": ["sucesso", "Bem-vindo(a), Ana!"]}],
  "_permanent": true,
  "usuario": {"email": "ana@x.com", "id": 2, "nome": "Ana Souza"}
}
```

Conclusões:

1. **Qualquer pessoa consegue ler** o que está na sessão → por isso **nunca** guardamos senha ou dado sensível nela, só `id`, `nome` e `email`.
2. **Ninguém consegue alterar** sem a `SECRET_KEY`: se alguém trocar `"id": 2` por `"id": 1`, a assinatura deixa de bater e o Flask ignora o cookie (o usuário aparece como deslogado).
3. A `SECRET_KEY` é o que segura tudo → ela fica no `.env`, que está no `.gitignore` e **não vai para o GitHub**.

---

## 4. Proteções do cookie (configuradas em `main.py`)

```python
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', ...)        # assina o cookie
app.config['SESSION_COOKIE_NAME'] = 'studyplan_sessao'
app.config['SESSION_COOKIE_HTTPONLY'] = True                   # JS não lê o cookie
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'                  # não vai em POST de outro site
app.config['SESSION_COOKIE_SECURE'] = os.getenv('FLASK_ENV_PRODUCAO') == '1'  # só HTTPS
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=1)   # expira em 1 dia
```

| Flag | O que faz | Ataque que evita |
|------|-----------|------------------|
| `HttpOnly` | O cookie não aparece em `document.cookie`. | Roubo da sessão por um script injetado (XSS). |
| `SameSite=Lax` | O navegador não manda o cookie em formulários POST vindos de outro site. | CSRF (outro site enviando formulário em seu nome). |
| `Secure` | O cookie só trafega em HTTPS. | Alguém na mesma rede Wi-Fi lendo o cookie. Fica desligado em `localhost` (que é HTTP). |
| `Expires` / 1 dia | A sessão acaba sozinha depois de 1 dia. | Sessão esquecida aberta em computador do laboratório. |

Cabeçalho real enviado pelo servidor no login:

```
Set-Cookie: studyplan_sessao=.eJwN…; Expires=Sat, 28 Nov 2026 16:44:27 GMT; HttpOnly; Path=/; SameSite=Lax
```

---

## 5. Outras proteções ligadas à sessão

| Proteção | Como foi feita |
|----------|----------------|
| **Senha com hash** | `generate_password_hash(senha)` no cadastro e `check_password_hash(hash, senha)` no login (Werkzeug, já vem com o Flask). O banco guarda algo como `scrypt:32768:8:1$…`, nunca a senha. |
| **Mensagem genérica** | "E-mail ou senha incorretos" — não conta se o e-mail existe. |
| **Token CSRF** | Na primeira página, o servidor sorteia um token (`secrets.token_hex(16)`) e guarda em `session['csrf']`. Todo formulário POST leva `<input type="hidden" name="csrf">`. O `@app.before_request` recusa (erro 400) qualquer POST cujo token não bata com o da sessão. |
| **Autorização por dono** | Toda consulta usa `WHERE usuario_id = ?` com o id da sessão. Abrir `/materia/1` de outro aluno dá 404. |
| **Redirecionamento seguro** | Depois do login, o parâmetro `proximo` só é aceito se começar com `/` (não manda o aluno para outro site). |
| **Fixação de sessão** | `session.clear()` antes de gravar o usuário no login. |

---

## 6. Como ver isso funcionando no navegador

1. Rode o site (`flask --app main run --debug`) e abra `http://127.0.0.1:5000`.
2. Aperte **F12** → aba **Application** (Chrome) ou **Armazenamento** (Firefox) → **Cookies** → `http://127.0.0.1:5000`.
3. Abra a página **Entrar** (ainda sem logar): já aparece o `studyplan_sessao`, guardando só o token CSRF do formulário.
4. Entre com `demo@studyplan.com` / `demo123`: o valor do cookie muda e a coluna **HttpOnly** fica marcada.
5. Na aba **Console**, digite `document.cookie` → volta vazio, porque o cookie é `HttpOnly`.
6. Edite o valor do cookie à mão (troque uma letra) e recarregue `/painel` → você é mandado para Entrar, porque a assinatura não bate.
7. Clique em **Sair** → a sessão é limpa e o cookie é apagado (volta a aparecer só quando você abrir outro formulário).

---

## 7. Resumo

- **Cookie** = o "crachá" que o navegador mostra em toda requisição.
- **Sessão** = o que o servidor sabe sobre o dono do crachá.
- No **Flask**, a sessão vai **dentro** do cookie, **assinada** com a `SECRET_KEY`: dá para ler, não dá para falsificar.
- No **Express** do exemplo, o cookie leva só um **ID** e os dados ficam no **MongoDB**.
- `HttpOnly`, `SameSite`, `Secure`, validade, hash de senha e token CSRF fecham as brechas mais comuns.
