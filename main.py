"""
StudyPlan — servidor Flask.

Organização do arquivo (de cima para baixo):
  1. Configuração do Flask, da sessão e do cookie
  2. Banco de dados SQLite (sqlite3 nativo, sem ORM)
  3. Funções de apoio (login obrigatório, CSRF, cálculos)
  4. Rotas públicas (início, sobre)
  5. Autenticação (cadastro, entrar, sair, perfil)
  6. Matérias (listar, criar, editar, excluir, detalhe)
  7. Estudos (registrar, excluir)
  8. Painel
"""

import os
import secrets
import sqlite3
from datetime import date, datetime, timedelta
from functools import wraps

from dotenv import load_dotenv
from flask import (Flask, abort, flash, g, redirect, render_template, request,
                   session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash

load_dotenv()  # lê as variáveis do arquivo .env (veja .env.example)


# ============================================================
# 1. Configuração
# ============================================================

app = Flask(__name__,
    static_url_path='',
    static_folder='static')

# A SECRET_KEY assina o cookie da sessão. Sem ela, qualquer pessoa poderia
# alterar o cookie e "virar" outro usuário. Em produção ela vem do .env.
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'troque-esta-chave-no-env')

# Configuração do cookie da sessão (explicada em docs/autenticacao-sessions-cookies.md)
app.config['SESSION_COOKIE_NAME'] = 'studyplan_sessao'
app.config['SESSION_COOKIE_HTTPONLY'] = True      # JavaScript não consegue ler o cookie
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'     # cookie não vai em POST vindo de outro site
app.config['SESSION_COOKIE_SECURE'] = os.getenv('FLASK_ENV_PRODUCAO') == '1'  # só HTTPS em produção
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=1)  # sessão expira em 1 dia

DATABASE = os.getenv('DATABASE', os.path.join(app.root_path, 'studyplan.db'))


# ============================================================
# 2. Banco de dados
# ============================================================

def get_db():
    """Abre uma conexão por requisição e reaproveita dentro dela."""
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row          # linhas viram "dicionários"
        g.db.execute('PRAGMA foreign_keys = ON')  # respeita as chaves estrangeiras
    return g.db


@app.teardown_appcontext
def fechar_db(erro):
    db = g.pop('db', None)
    if db is not None:
        db.close()


ESQUEMA = """
CREATE TABLE IF NOT EXISTS usuarios (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT NOT NULL,
    email       TEXT NOT NULL UNIQUE,          -- não pode haver 2 contas com o mesmo e-mail
    senha_hash  TEXT NOT NULL,                 -- nunca guardamos a senha pura
    criado_em   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS materias (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id  INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    nome        TEXT NOT NULL,
    professor   TEXT NOT NULL DEFAULT '',
    data_prova  TEXT,                          -- formato AAAA-MM-DD
    criado_em   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS estudos (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    materia_id  INTEGER NOT NULL REFERENCES materias(id) ON DELETE CASCADE,
    usuario_id  INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE CASCADE,
    data        TEXT NOT NULL,                 -- formato AAAA-MM-DD
    minutos     INTEGER NOT NULL,
    assunto     TEXT NOT NULL,
    exercicios  INTEGER NOT NULL,
    acertos     INTEGER NOT NULL,
    observacoes TEXT NOT NULL DEFAULT '',
    criado_em   TEXT NOT NULL
);
"""

# Conta de demonstração, criada na primeira vez que o site sobe.
DEMO_EMAIL = 'demo@studyplan.com'
DEMO_SENHA = 'demo123'

DEMO_MATERIAS = [
    ("Probabilidade e Estatística", "Prof. Marcos Lima", "2026-12-07", [
        ("2026-11-13", 120, "Média e mediana", 12, 7),
        ("2026-11-16", 120, "Variância", 14, 8),
        ("2026-11-20", 120, "Desvio padrão", 10, 6),
    ]),
    ("Laboratório de Programação III", "Profa. Carla Mendes", "2026-12-10", [
        ("2026-11-14", 120, "Formulários HTML", 15, 11),
        ("2026-11-21", 120, "Rotas no Flask", 10, 7),
    ]),
    ("Interação Humano-Computador", "Prof. Rafael Costa", "2026-12-14", [
        ("2026-11-15", 180, "Heurísticas de Nielsen", 12, 10),
        ("2026-11-22", 120, "Acessibilidade (WCAG)", 8, 7),
    ]),
    ("Arquitetura de Computadores", "Prof. André Souza", "2026-12-17", [
        ("2026-11-17", 120, "Sistemas de numeração", 10, 9),
        ("2026-11-23", 60, "Portas lógicas", 15, 12),
    ]),
    ("Empreendedorismo", "Profa. Beatriz Nunes", "2026-12-19", []),
]


def agora():
    return datetime.now().isoformat(timespec='seconds')


def init_db():
    """Cria as tabelas e, se o banco estiver vazio, a conta de demonstração."""
    db = sqlite3.connect(DATABASE)
    db.executescript(ESQUEMA)

    tem_usuario = db.execute('SELECT COUNT(*) FROM usuarios').fetchone()[0]
    if tem_usuario == 0:
        print('Criando a conta de demonstração (demo@studyplan.com / demo123)...')
        cur = db.execute(
            'INSERT INTO usuarios (nome, email, senha_hash, criado_em) VALUES (?, ?, ?, ?)',
            ('Estudante Demo', DEMO_EMAIL, generate_password_hash(DEMO_SENHA), agora()))
        usuario_id = cur.lastrowid
        for nome, professor, prova, estudos in DEMO_MATERIAS:
            cur = db.execute(
                'INSERT INTO materias (usuario_id, nome, professor, data_prova, criado_em) VALUES (?, ?, ?, ?, ?)',
                (usuario_id, nome, professor, prova, agora()))
            materia_id = cur.lastrowid
            for data_estudo, minutos, assunto, exercicios, acertos in estudos:
                db.execute(
                    '''INSERT INTO estudos (materia_id, usuario_id, data, minutos, assunto,
                       exercicios, acertos, criado_em) VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                    (materia_id, usuario_id, data_estudo, minutos, assunto, exercicios, acertos, agora()))
    db.commit()
    db.close()


# ============================================================
# 3. Funções de apoio
# ============================================================

def usuario_logado():
    """Devolve o usuário guardado na sessão (ou None)."""
    return session.get('usuario')


def login_obrigatorio(rota):
    """Decorador: se não houver usuário na sessão, manda para /entrar.

    Equivale ao middleware requireAuth do exemplo em Express.
    """
    @wraps(rota)
    def verificar(*args, **kwargs):
        if usuario_logado() is None:
            flash('Entre na sua conta para continuar.', 'aviso')
            return redirect(url_for('entrar', proximo=request.path))
        return rota(*args, **kwargs)
    return verificar


def gerar_token_csrf():
    """Token guardado na sessão e repetido em cada formulário POST."""
    if 'csrf' not in session:
        session['csrf'] = secrets.token_hex(16)
    return session['csrf']


@app.before_request
def conferir_csrf():
    """Bloqueia POST que não veio de um formulário do próprio site."""
    if request.method == 'POST':
        token = request.form.get('csrf')
        if not token or token != session.get('csrf'):
            abort(400, 'Formulário expirado. Volte e tente de novo.')


@app.context_processor
def variaveis_dos_templates():
    """Variáveis disponíveis em todos os templates."""
    return {'usuario': usuario_logado(), 'csrf_token': gerar_token_csrf}


@app.template_filter('data_br')
def data_br(valor):
    """Converte '2026-12-07' em '07/12/2026'."""
    if not valor:
        return '—'
    try:
        return datetime.strptime(valor[:10], '%Y-%m-%d').strftime('%d/%m/%Y')
    except ValueError:
        return valor


@app.template_filter('horas')
def formatar_horas(minutos):
    """Converte minutos em texto: 90 -> '1 h 30 min'."""
    minutos = int(minutos or 0)
    h, m = divmod(minutos, 60)
    if h and m:
        return f'{h} h {m} min'
    if h:
        return f'{h} h'
    return f'{m} min'


def calcular_acerto(exercicios, acertos):
    if not exercicios:
        return 0
    return round(acertos * 100 / exercicios)


def buscar_materias(usuario_id):
    """Lista as matérias do usuário com horas e acerto já calculados."""
    linhas = get_db().execute('''
        SELECT m.id, m.nome, m.professor, m.data_prova,
               COALESCE(SUM(e.minutos), 0)    AS minutos,
               COALESCE(SUM(e.exercicios), 0) AS exercicios,
               COALESCE(SUM(e.acertos), 0)    AS acertos,
               COUNT(e.id)                    AS total_estudos
        FROM materias m
        LEFT JOIN estudos e ON e.materia_id = m.id
        WHERE m.usuario_id = ?
        GROUP BY m.id
        ORDER BY m.data_prova IS NULL, m.data_prova, m.nome
    ''', (usuario_id,)).fetchall()

    materias = []
    for linha in linhas:
        materia = dict(linha)
        materia['horas'] = round(materia['minutos'] / 60, 1)
        materia['acerto'] = calcular_acerto(materia['exercicios'], materia['acertos'])
        materias.append(materia)
    return materias


def buscar_materia_do_usuario(materia_id):
    """Só devolve a matéria se ela for do usuário logado (autorização)."""
    materia = get_db().execute(
        'SELECT * FROM materias WHERE id = ? AND usuario_id = ?',
        (materia_id, usuario_logado()['id'])).fetchone()
    if materia is None:
        abort(404)
    return materia


def ler_inteiro(nome_campo):
    try:
        return int(request.form.get(nome_campo, ''))
    except ValueError:
        return None


def data_valida(texto):
    try:
        datetime.strptime(texto, '%Y-%m-%d')
        return True
    except ValueError:
        return False


# ============================================================
# 4. Rotas públicas
# ============================================================

@app.get("/")
def home():
    return render_template("home.html")


@app.get("/sobre")
def about():
    return render_template("about.html")


# ============================================================
# 5. Autenticação
# ============================================================

@app.get("/cadastro")
def cadastro():
    if usuario_logado():
        return redirect(url_for('painel'))
    return render_template("cadastro.html", erro=None, valores={})


@app.post("/cadastro")
def cadastro_enviar():
    nome = request.form.get('nome', '').strip()
    email = request.form.get('email', '').strip().lower()
    senha = request.form.get('senha', '')
    senha2 = request.form.get('senha2', '')
    valores = {'nome': nome, 'email': email}

    # Validação no servidor (nunca confiar só no HTML)
    erro = None
    if not nome or not email or not senha:
        erro = 'Preencha nome, e-mail e senha.'
    elif '@' not in email or '.' not in email.split('@')[-1]:
        erro = 'Digite um e-mail válido, como nome@email.com.'
    elif len(senha) < 6:
        erro = 'A senha deve ter pelo menos 6 caracteres.'
    elif senha != senha2:
        erro = 'As senhas não são iguais. Digite a mesma senha nos dois campos.'

    if erro:
        return render_template("cadastro.html", erro=erro, valores=valores), 400

    try:
        get_db().execute(
            'INSERT INTO usuarios (nome, email, senha_hash, criado_em) VALUES (?, ?, ?, ?)',
            (nome, email, generate_password_hash(senha), agora()))
        get_db().commit()
    except sqlite3.IntegrityError:  # e-mail repetido (UNIQUE)
        erro = 'Este e-mail já tem conta. Use outro e-mail ou entre na sua conta.'
        return render_template("cadastro.html", erro=erro, valores=valores), 400

    flash('Conta criada! Agora é só entrar com o seu e-mail e senha.', 'sucesso')
    return redirect(url_for('entrar', email=email))


@app.get("/entrar")
def entrar():
    if usuario_logado():
        return redirect(url_for('painel'))
    return render_template("entrar.html", erro=None,
                           email=request.args.get('email', ''),
                           proximo=request.args.get('proximo', ''))


@app.post("/entrar")
def entrar_enviar():
    email = request.form.get('email', '').strip().lower()
    senha = request.form.get('senha', '')
    proximo = request.form.get('proximo', '')

    if not email or not senha:
        return render_template("entrar.html", erro='Preencha e-mail e senha.',
                               email=email, proximo=proximo), 400

    usuario = get_db().execute('SELECT * FROM usuarios WHERE email = ?', (email,)).fetchone()

    # Mensagem genérica: não contamos se o erro foi no e-mail ou na senha
    if usuario is None or not check_password_hash(usuario['senha_hash'], senha):
        return render_template("entrar.html", erro='E-mail ou senha incorretos.',
                               email=email, proximo=proximo), 401

    # Login certo: guardamos o mínimo necessário na sessão
    session.clear()
    session.permanent = True  # usa PERMANENT_SESSION_LIFETIME (1 dia)
    session['usuario'] = {'id': usuario['id'], 'nome': usuario['nome'], 'email': usuario['email']}

    flash(f"Bem-vindo(a), {usuario['nome'].split()[0]}!", 'sucesso')

    # Só redireciona para caminhos internos (evita mandar o usuário para outro site)
    if proximo.startswith('/') and not proximo.startswith('//'):
        return redirect(proximo)
    return redirect(url_for('painel'))


@app.post("/sair")
def sair():
    session.clear()  # apaga os dados da sessão; o navegador recebe um cookie vazio
    flash('Você saiu da sua conta.', 'sucesso')
    return redirect(url_for('home'))


@app.get("/perfil")
@login_obrigatorio
def perfil():
    db = get_db()
    usuario_id = usuario_logado()['id']
    dados = db.execute('SELECT nome, email, criado_em FROM usuarios WHERE id = ?',
                       (usuario_id,)).fetchone()
    totais = db.execute('''
        SELECT COUNT(*) AS estudos, COALESCE(SUM(minutos), 0) AS minutos
        FROM estudos WHERE usuario_id = ?''', (usuario_id,)).fetchone()
    total_materias = db.execute('SELECT COUNT(*) FROM materias WHERE usuario_id = ?',
                                (usuario_id,)).fetchone()[0]
    return render_template("perfil.html", dados=dados, totais=totais,
                           total_materias=total_materias)


# ============================================================
# 6. Matérias
# ============================================================

@app.get("/materias")
@login_obrigatorio
def minhas_materias():
    return render_template("materias.html", materias=buscar_materias(usuario_logado()['id']))


def validar_materia():
    nome = request.form.get('nome', '').strip()
    professor = request.form.get('professor', '').strip()
    data_prova = request.form.get('data_prova', '').strip()
    valores = {'nome': nome, 'professor': professor, 'data_prova': data_prova}

    erro = None
    if not nome:
        erro = 'Digite o nome da matéria.'
    elif len(nome) > 80:
        erro = 'O nome da matéria pode ter no máximo 80 letras.'
    elif data_prova and not data_valida(data_prova):
        erro = 'A data da prova não é válida.'
    return valores, erro


@app.get("/materias/nova")
@login_obrigatorio
def materia_nova():
    return render_template("materia_form.html", materia=None, valores={}, erro=None)


@app.post("/materias/nova")
@login_obrigatorio
def materia_nova_enviar():
    valores, erro = validar_materia()
    if erro:
        return render_template("materia_form.html", materia=None, valores=valores, erro=erro), 400

    db = get_db()
    cur = db.execute(
        'INSERT INTO materias (usuario_id, nome, professor, data_prova, criado_em) VALUES (?, ?, ?, ?, ?)',
        (usuario_logado()['id'], valores['nome'], valores['professor'],
         valores['data_prova'] or None, agora()))
    db.commit()
    flash(f"Matéria “{valores['nome']}” cadastrada.", 'sucesso')
    return redirect(url_for('materia', id=cur.lastrowid))


@app.get("/materia/<int:id>")
@login_obrigatorio
def materia(id):
    buscar_materia_do_usuario(id)  # 404 se não for do usuário
    resumo = next(m for m in buscar_materias(usuario_logado()['id']) if m['id'] == id)
    estudos = get_db().execute(
        'SELECT * FROM estudos WHERE materia_id = ? ORDER BY data DESC, id DESC', (id,)).fetchall()
    return render_template("materia.html", materia=resumo, estudos=estudos)


@app.get("/materia/<int:id>/editar")
@login_obrigatorio
def materia_editar(id):
    materia = buscar_materia_do_usuario(id)
    return render_template("materia_form.html", materia=materia, valores=dict(materia), erro=None)


@app.post("/materia/<int:id>/editar")
@login_obrigatorio
def materia_editar_enviar(id):
    materia = buscar_materia_do_usuario(id)
    valores, erro = validar_materia()
    if erro:
        return render_template("materia_form.html", materia=materia, valores=valores, erro=erro), 400

    db = get_db()
    db.execute('UPDATE materias SET nome = ?, professor = ?, data_prova = ? WHERE id = ? AND usuario_id = ?',
               (valores['nome'], valores['professor'], valores['data_prova'] or None,
                id, usuario_logado()['id']))
    db.commit()
    flash('Matéria atualizada.', 'sucesso')
    return redirect(url_for('materia', id=id))


@app.post("/materia/<int:id>/excluir")
@login_obrigatorio
def materia_excluir(id):
    materia = buscar_materia_do_usuario(id)
    db = get_db()
    db.execute('DELETE FROM materias WHERE id = ? AND usuario_id = ?', (id, usuario_logado()['id']))
    db.commit()
    flash(f"Matéria “{materia['nome']}” excluída, junto com os estudos dela.", 'sucesso')
    return redirect(url_for('minhas_materias'))


# ============================================================
# 7. Estudos
# ============================================================

@app.get("/registrar")
@login_obrigatorio
def registrar():
    materias = buscar_materias(usuario_logado()['id'])
    valores = {'materia': request.args.get('materia', ''), 'data': date.today().isoformat()}
    return render_template("registrar.html", materias=materias, valores=valores, erro=None)


@app.post("/registrar")
@login_obrigatorio
def registrar_enviar():
    usuario_id = usuario_logado()['id']
    materias = buscar_materias(usuario_id)

    valores = {
        'materia': request.form.get('materia', ''),
        'data': request.form.get('data', '').strip(),
        'tempo': request.form.get('tempo', ''),
        'assunto': request.form.get('assunto', '').strip(),
        'exercicios': request.form.get('exercicios', ''),
        'acertos': request.form.get('acertos', ''),
        'observacoes': request.form.get('observacoes', '').strip(),
    }
    materia_id = ler_inteiro('materia')
    tempo = ler_inteiro('tempo')
    exercicios = ler_inteiro('exercicios')
    acertos = ler_inteiro('acertos')

    erro = None
    if materia_id not in [m['id'] for m in materias]:
        erro = 'Escolha uma das suas matérias.'
    elif not data_valida(valores['data']):
        erro = 'Informe a data do estudo.'
    elif tempo is None or not 1 <= tempo <= 600:
        erro = 'O tempo deve ser entre 1 e 600 minutos.'
    elif not valores['assunto']:
        erro = 'Escreva o assunto que você estudou.'
    elif exercicios is None or not 0 <= exercicios <= 500:
        erro = 'Exercícios feitos deve ser um número entre 0 e 500.'
    elif acertos is None or acertos < 0:
        erro = 'Exercícios certos deve ser um número a partir de 0.'
    elif acertos > exercicios:
        erro = 'Exercícios certos não pode ser maior que exercícios feitos.'

    if erro:
        return render_template("registrar.html", materias=materias, valores=valores, erro=erro), 400

    db = get_db()
    db.execute('''INSERT INTO estudos (materia_id, usuario_id, data, minutos, assunto,
                  exercicios, acertos, observacoes, criado_em) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
               (materia_id, usuario_id, valores['data'], tempo, valores['assunto'],
                exercicios, acertos, valores['observacoes'], agora()))
    db.commit()
    flash(f"Estudo registrado: {valores['assunto']} ({acertos} de {exercicios} certos).", 'sucesso')
    return redirect(url_for('materia', id=materia_id))


@app.post("/estudo/<int:id>/excluir")
@login_obrigatorio
def estudo_excluir(id):
    db = get_db()
    estudo = db.execute('SELECT * FROM estudos WHERE id = ? AND usuario_id = ?',
                        (id, usuario_logado()['id'])).fetchone()
    if estudo is None:
        abort(404)
    db.execute('DELETE FROM estudos WHERE id = ?', (id,))
    db.commit()
    flash('Estudo excluído.', 'sucesso')
    return redirect(url_for('materia', id=estudo['materia_id']))


# ============================================================
# 8. Painel
# ============================================================

@app.get("/painel")
@login_obrigatorio
def painel():
    materias = buscar_materias(usuario_logado()['id'])

    minutos = sum(m['minutos'] for m in materias)
    exercicios = sum(m['exercicios'] for m in materias)
    acertos = sum(m['acertos'] for m in materias)

    hoje = date.today().isoformat()
    futuras = [m for m in materias if m['data_prova'] and m['data_prova'] >= hoje]
    proxima = min(futuras, key=lambda m: m['data_prova']) if futuras else None

    resumo = {
        'minutos': minutos,
        'acerto': calcular_acerto(exercicios, acertos) if exercicios else None,
        'proxima': proxima,
    }
    return render_template("painel.html", materias=materias, resumo=resumo)


# ============================================================
# Páginas de erro
# ============================================================

@app.errorhandler(404)
def nao_encontrado(erro):
    return render_template("erro.html", codigo=404,
                           mensagem="Página não encontrada."), 404


@app.errorhandler(400)
def requisicao_invalida(erro):
    return render_template("erro.html", codigo=400, mensagem=erro.description), 400


# Cria as tabelas quando o servidor sobe
init_db()
