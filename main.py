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

from catalogo import areas_ordenadas, todas_as_materias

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


def iniciar_sessao(usuario):
    """Guarda o usuário na sessão (só o necessário: nunca a senha)."""
    session.clear()           # descarta sessão antiga (evita fixação de sessão)
    session.permanent = True  # usa PERMANENT_SESSION_LIFETIME (1 dia)
    session['usuario'] = {'id': usuario['id'], 'nome': usuario['nome'], 'email': usuario['email']}


def login_obrigatorio(rota):
    """Decorador: se não houver usuário na sessão, manda para /entrar.

    Equivale ao middleware requireAuth do exemplo em Express.
    """
    @wraps(rota)
    def verificar(*args, **kwargs):
        if usuario_logado() is None:
            flash('Entre na sua conta para ver essa página.', 'aviso')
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
    usuario = usuario_logado()
    tem_materias = False
    if usuario:
        tem_materias = get_db().execute('SELECT 1 FROM materias WHERE usuario_id = ? LIMIT 1',
                                        (usuario['id'],)).fetchone() is not None
    return {'usuario': usuario, 'tem_materias': tem_materias, 'csrf_token': gerar_token_csrf}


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


@app.template_filter('dias_ate')
def dias_ate(valor):
    """Texto amigável para a distância até uma data: 'hoje', 'amanhã', 'em 18 dias'."""
    if not valor:
        return ''
    dias = (datetime.strptime(valor[:10], '%Y-%m-%d').date() - date.today()).days
    if dias < 0:
        return 'já passou'
    if dias == 0:
        return 'é hoje'
    if dias == 1:
        return 'é amanhã'
    return f'faltam {dias} dias'


@app.template_filter('dias_restantes')
def dias_restantes(valor):
    """Número de dias até uma data (negativo se já passou)."""
    return (datetime.strptime(valor[:10], '%Y-%m-%d').date() - date.today()).days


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

    # Assunto com o pior acerto de cada matéria (só estudos com exercícios)
    piores = {}
    for linha in get_db().execute('''
        SELECT materia_id, assunto, exercicios, acertos
        FROM estudos
        WHERE usuario_id = ? AND exercicios > 0
        ORDER BY CAST(acertos AS REAL) / exercicios, data DESC
    ''', (usuario_id,)):
        piores.setdefault(linha['materia_id'], dict(linha))  # o primeiro é o pior

    materias = []
    for linha in linhas:
        materia = dict(linha)
        materia['horas'] = round(materia['minutos'] / 60, 1)
        materia['acerto'] = calcular_acerto(materia['exercicios'], materia['acertos'])
        materia['pior_assunto'] = piores.get(materia['id'])
        materia['situacao'] = situacao(materia)
        materias.append(materia)
    return materias


# Situação de cada matéria (regra do PRD, seção 4.7). A ordem define a prioridade no painel.
SITUACOES = ['revisar', 'atencao', 'sem_exercicios', 'sem_estudos', 'em_dia']


def situacao(materia):
    if materia['total_estudos'] == 0:
        return 'sem_estudos'     # nenhum estudo ainda
    if materia['exercicios'] == 0:
        return 'sem_exercicios'    # estudou (leitura, vídeo), mas sem exercícios para medir
    if materia['acerto'] < 70:
        return 'revisar'
    if materia['acerto'] < 80:
        return 'atencao'
    return 'em_dia'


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
    return render_template("cadastro.html", erro=None, campo=None, valores={})


@app.post("/cadastro")
def cadastro_enviar():
    nome = request.form.get('nome', '').strip()
    email = request.form.get('email', '').strip().lower()
    senha = request.form.get('senha', '')
    senha2 = request.form.get('senha2', '')
    valores = {'nome': nome, 'email': email}

    # Validação no servidor (nunca confiar só no HTML).
    # "campo" diz qual campo destacar em vermelho na tela.
    erro, campo = None, None
    if not nome:
        erro, campo = 'Digite o seu nome.', 'nome'
    elif not email:
        erro, campo = 'Digite o seu e-mail.', 'email'
    elif '@' not in email or '.' not in email.split('@')[-1]:
        erro, campo = 'Esse e-mail parece incompleto. Use o formato nome@email.com.', 'email'
    elif len(senha) < 6:
        erro, campo = 'A senha precisa ter pelo menos 6 caracteres.', 'senha'
    elif senha != senha2:
        erro, campo = 'As duas senhas estão diferentes. Digite a mesma senha nos dois campos.', 'senha2'

    if erro:
        return render_template("cadastro.html", erro=erro, campo=campo, valores=valores), 400

    db = get_db()
    try:
        cur = db.execute(
            'INSERT INTO usuarios (nome, email, senha_hash, criado_em) VALUES (?, ?, ?, ?)',
            (nome, email, generate_password_hash(senha), agora()))
        db.commit()
    except sqlite3.IntegrityError:  # e-mail repetido (UNIQUE)
        erro = 'Esse e-mail já tem uma conta. Entre com ele ou use outro e-mail.'
        return render_template("cadastro.html", erro=erro, campo='email', valores=valores), 400

    # Conta criada: já deixamos o aluno logado (não precisa digitar a senha de novo).
    iniciar_sessao({'id': cur.lastrowid, 'nome': nome, 'email': email})
    flash(f'Conta criada! Bem-vindo(a), {nome.split()[0]}. Comece cadastrando a sua primeira matéria.', 'sucesso')
    return redirect(url_for('painel'))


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
        return render_template("entrar.html", erro='E-mail ou senha incorretos. Confira e tente de novo.',
                               email=email, proximo=proximo), 401

    iniciar_sessao(usuario)
    flash(f"Que bom te ver, {usuario['nome'].split()[0]}!", 'sucesso')

    # Só redireciona para caminhos internos (evita mandar o usuário para outro site)
    if proximo.startswith('/') and not proximo.startswith('//'):
        return redirect(proximo)
    return redirect(url_for('painel'))


@app.post("/demo")
def entrar_demo():
    """Botão "Ver um exemplo pronto" do Início: entra na conta de demonstração."""
    usuario = get_db().execute('SELECT * FROM usuarios WHERE email = ?', (DEMO_EMAIL,)).fetchone()
    if usuario is None:
        abort(404)
    iniciar_sessao(usuario)
    flash('Você está na conta de demonstração. Fique à vontade para explorar; '
          'para guardar os seus estudos, crie a sua conta.', 'aviso')
    return redirect(url_for('painel'))


@app.post("/sair")
def sair():
    session.clear()  # apaga os dados da sessão; o navegador recebe um cookie vazio
    flash('Você saiu da sua conta. Até a próxima!', 'sucesso')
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
    """Visão completa do plano: todas as matérias, com filtro por situação.

    (O Painel mostra só o que fazer agora; aqui o aluno vê e gerencia tudo.)
    """
    materias = buscar_materias(usuario_logado()['id'])
    contagem = {s: sum(1 for m in materias if m['situacao'] == s) for s in SITUACOES}

    filtro = request.args.get('situacao', '')
    if filtro not in SITUACOES:
        filtro = ''  # valor desconhecido na URL = mostrar todas
    visiveis = [m for m in materias if not filtro or m['situacao'] == filtro]
    return render_template("materias.html", materias=visiveis, total=len(materias),
                           contagem=contagem, filtro=filtro)


def validar_materia(materia_id=None):
    """Lê e confere o formulário de matéria. Devolve (valores, erro, campo)."""
    nome = ' '.join(request.form.get('nome', '').split())  # tira espaços repetidos
    professor = request.form.get('professor', '').strip()
    data_prova = request.form.get('data_prova', '').strip()
    valores = {'nome': nome, 'professor': professor, 'data_prova': data_prova}

    if not nome:
        return valores, 'Escolha uma matéria da lista ou digite o nome dela.', 'nome'
    if len(nome) > 80:
        return valores, 'O nome da matéria pode ter no máximo 80 caracteres.', 'nome'
    if data_prova and not data_valida(data_prova):
        return valores, 'Essa data de prova não é válida. Use o calendário do campo.', 'data_prova'

    # O mesmo aluno não pode ter duas matérias com o mesmo nome (sem diferenciar maiúsculas)
    repetida = get_db().execute(
        'SELECT id FROM materias WHERE usuario_id = ? AND lower(nome) = lower(?) AND id != ?',
        (usuario_logado()['id'], nome, materia_id or 0)).fetchone()
    if repetida:
        return valores, f'Você já tem a matéria “{nome}” no seu plano.', 'nome'
    return valores, None, None


def render_form_materia(materia, valores, erro=None, campo=None, status=200):
    """Mostra o formulário de matéria com o catálogo de sugestões."""
    ja_tem = {m['nome'].casefold() for m in buscar_materias(usuario_logado()['id'])}
    return render_template("materia_form.html", materia=materia, valores=valores, erro=erro,
                           campo=campo, catalogo=todas_as_materias(), areas=areas_ordenadas(),
                           ja_tem=ja_tem), status


@app.get("/materias/nova")
@login_obrigatorio
def materia_nova():
    # ?nome=... vem dos botões "Escolher por área" (funciona mesmo sem JavaScript)
    return render_form_materia(None, {'nome': request.args.get('nome', '')})


@app.post("/materias/nova")
@login_obrigatorio
def materia_nova_enviar():
    valores, erro, campo = validar_materia()
    if erro:
        return render_form_materia(None, valores, erro, campo, 400)

    db = get_db()
    cur = db.execute(
        'INSERT INTO materias (usuario_id, nome, professor, data_prova, criado_em) VALUES (?, ?, ?, ?, ?)',
        (usuario_logado()['id'], valores['nome'], valores['professor'],
         valores['data_prova'] or None, agora()))
    db.commit()
    flash(f"“{valores['nome']}” entrou no seu plano. Agora registre o seu primeiro estudo dela.", 'sucesso')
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
    return render_form_materia(materia, dict(materia))


@app.post("/materia/<int:id>/editar")
@login_obrigatorio
def materia_editar_enviar(id):
    materia = buscar_materia_do_usuario(id)
    valores, erro, campo = validar_materia(id)
    if erro:
        return render_form_materia(materia, valores, erro, campo, 400)

    db = get_db()
    db.execute('UPDATE materias SET nome = ?, professor = ?, data_prova = ? WHERE id = ? AND usuario_id = ?',
               (valores['nome'], valores['professor'], valores['data_prova'] or None,
                id, usuario_logado()['id']))
    db.commit()
    flash('Alterações salvas.', 'sucesso')
    return redirect(url_for('materia', id=id))


@app.post("/materia/<int:id>/excluir")
@login_obrigatorio
def materia_excluir(id):
    materia = buscar_materia_do_usuario(id)
    db = get_db()
    db.execute('DELETE FROM materias WHERE id = ? AND usuario_id = ?', (id, usuario_logado()['id']))
    db.commit()
    flash(f"“{materia['nome']}” foi excluída do seu plano, junto com os estudos dela.", 'sucesso')
    return redirect(url_for('minhas_materias'))


# ============================================================
# 7. Estudos
# ============================================================

def ler_estudo(materias):
    """Lê e confere o formulário de estudo. Devolve (valores, dados, erro, campo).

    O tempo chega em dois campos (horas e minutos), porque as pessoas pensam
    em "1 hora e meia", e é guardado no banco só em minutos.
    """
    valores = {
        'materia': request.form.get('materia', ''),
        'data': request.form.get('data', '').strip(),
        'horas': request.form.get('horas', '').strip(),
        'minutos': request.form.get('minutos', '').strip(),
        'assunto': ' '.join(request.form.get('assunto', '').split()),
        'exercicios': request.form.get('exercicios', '').strip(),
        'acertos': request.form.get('acertos', '').strip(),
        'observacoes': request.form.get('observacoes', '').strip(),
    }
    materia_id = ler_inteiro('materia')
    horas = ler_inteiro('horas') if valores['horas'] else 0
    minutos = ler_inteiro('minutos') if valores['minutos'] else 0
    exercicios = ler_inteiro('exercicios') if valores['exercicios'] else 0
    acertos = ler_inteiro('acertos') if valores['acertos'] else 0

    def falha(erro, campo):
        return valores, None, erro, campo

    if materia_id not in [m['id'] for m in materias]:
        return falha('Escolha a matéria que você estudou.', 'materia')
    if not data_valida(valores['data']):
        return falha('Informe o dia em que você estudou.', 'data')
    if valores['data'] > date.today().isoformat():
        return falha('A data do estudo não pode ser no futuro.', 'data')
    if horas is None or not 0 <= horas <= 10:
        return falha('As horas devem ser um número de 0 a 10.', 'horas')
    if minutos is None or not 0 <= minutos <= 59:
        return falha('Os minutos devem ser um número de 0 a 59.', 'minutos')
    total = horas * 60 + minutos
    if total < 1:
        return falha('Diga quanto tempo você estudou (horas e/ou minutos).', 'horas')
    if not valores['assunto']:
        return falha('Escreva o assunto que você estudou. Ex.: Frações.', 'assunto')
    if len(valores['assunto']) > 120:
        return falha('O assunto pode ter no máximo 120 caracteres.', 'assunto')
    if exercicios is None or not 0 <= exercicios <= 500:
        return falha('O número de exercícios feitos deve ser de 0 a 500.', 'exercicios')
    if acertos is None or acertos < 0:
        return falha('O número de acertos deve ser 0 ou mais.', 'acertos')
    if acertos > exercicios:
        return falha(f'Você acertou {acertos}, mas fez só {exercicios} exercícios. '
                     'O número de acertos não pode ser maior.', 'acertos')

    dados = {'materia_id': materia_id, 'data': valores['data'], 'minutos': total,
             'assunto': valores['assunto'], 'exercicios': exercicios, 'acertos': acertos,
             'observacoes': valores['observacoes']}
    return valores, dados, None, None


def render_form_estudo(materias, valores, estudo=None, erro=None, campo=None, status=200):
    hoje = date.today()
    return render_template("registrar.html", materias=materias, valores=valores, estudo=estudo,
                           erro=erro, campo=campo, hoje=hoje.isoformat(),
                           ontem=(hoje - timedelta(days=1)).isoformat()), status


def mensagem_estudo(dados, verbo):
    texto = f"Estudo de {data_br(dados['data'])} {verbo}: {dados['assunto']}, {formatar_horas(dados['minutos'])}"
    if dados['exercicios']:
        texto += f", {dados['acertos']} de {dados['exercicios']} certos"
    return texto + '.'


@app.get("/registrar")
@login_obrigatorio
def registrar():
    materias = buscar_materias(usuario_logado()['id'])
    valores = {'materia': request.args.get('materia', ''), 'data': date.today().isoformat()}
    return render_form_estudo(materias, valores)


@app.post("/registrar")
@login_obrigatorio
def registrar_enviar():
    usuario_id = usuario_logado()['id']
    materias = buscar_materias(usuario_id)
    valores, dados, erro, campo = ler_estudo(materias)
    if erro:
        return render_form_estudo(materias, valores, erro=erro, campo=campo, status=400)

    db = get_db()
    db.execute('''INSERT INTO estudos (materia_id, usuario_id, data, minutos, assunto,
                  exercicios, acertos, observacoes, criado_em) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
               (dados['materia_id'], usuario_id, dados['data'], dados['minutos'], dados['assunto'],
                dados['exercicios'], dados['acertos'], dados['observacoes'], agora()))
    db.commit()
    flash(mensagem_estudo(dados, 'registrado'), 'sucesso')
    return redirect(url_for('materia', id=dados['materia_id']))


def buscar_estudo_do_usuario(estudo_id):
    estudo = get_db().execute('SELECT * FROM estudos WHERE id = ? AND usuario_id = ?',
                              (estudo_id, usuario_logado()['id'])).fetchone()
    if estudo is None:
        abort(404)
    return estudo


@app.get("/estudo/<int:id>/editar")
@login_obrigatorio
def estudo_editar(id):
    estudo = buscar_estudo_do_usuario(id)
    horas, minutos = divmod(estudo['minutos'], 60)
    valores = {'materia': estudo['materia_id'], 'data': estudo['data'],
               'horas': horas, 'minutos': minutos, 'assunto': estudo['assunto'],
               'exercicios': estudo['exercicios'], 'acertos': estudo['acertos'],
               'observacoes': estudo['observacoes']}
    return render_form_estudo(buscar_materias(usuario_logado()['id']), valores, estudo=estudo)


@app.post("/estudo/<int:id>/editar")
@login_obrigatorio
def estudo_editar_enviar(id):
    estudo = buscar_estudo_do_usuario(id)
    materias = buscar_materias(usuario_logado()['id'])
    valores, dados, erro, campo = ler_estudo(materias)
    if erro:
        return render_form_estudo(materias, valores, estudo=estudo, erro=erro, campo=campo, status=400)

    db = get_db()
    db.execute('''UPDATE estudos SET materia_id = ?, data = ?, minutos = ?, assunto = ?,
                  exercicios = ?, acertos = ?, observacoes = ? WHERE id = ? AND usuario_id = ?''',
               (dados['materia_id'], dados['data'], dados['minutos'], dados['assunto'],
                dados['exercicios'], dados['acertos'], dados['observacoes'], id, usuario_logado()['id']))
    db.commit()
    flash(mensagem_estudo(dados, 'atualizado'), 'sucesso')
    return redirect(url_for('materia', id=dados['materia_id']))


@app.post("/estudo/<int:id>/excluir")
@login_obrigatorio
def estudo_excluir(id):
    estudo = buscar_estudo_do_usuario(id)
    db = get_db()
    db.execute('DELETE FROM estudos WHERE id = ?', (id,))
    db.commit()
    flash(f"Estudo “{estudo['assunto']}” excluído.", 'sucesso')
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

    # Últimos 7 dias (hoje incluído): tempo, número de estudos e em quantos dias estudou
    db = get_db()
    usuario_id = usuario_logado()['id']
    inicio_semana = (date.today() - timedelta(days=6)).isoformat()
    semana = db.execute('''
        SELECT COALESCE(SUM(minutos), 0) AS minutos, COUNT(*) AS estudos,
               COUNT(DISTINCT data) AS dias
        FROM estudos WHERE usuario_id = ? AND data >= ?''', (usuario_id, inicio_semana)).fetchone()

    # Bolinhas dos 7 dias: quais dias o aluno estudou
    datas_com_estudo = {linha['data'] for linha in db.execute(
        'SELECT DISTINCT data FROM estudos WHERE usuario_id = ? AND data >= ?',
        (usuario_id, inicio_semana))}
    nomes_dias = ['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom']
    dias = []
    for i in range(6, -1, -1):
        dia = date.today() - timedelta(days=i)
        dias.append({'rotulo': 'hoje' if i == 0 else nomes_dias[dia.weekday()],
                     'estudou': dia.isoformat() in datas_com_estudo})

    resumo = {
        'minutos': minutos,
        'acerto': calcular_acerto(exercicios, acertos) if exercicios else None,
        'proxima': proxima,
        'contagem': {s: sum(1 for m in materias if m['situacao'] == s) for s in SITUACOES},
        'semana': dict(semana),
        'dias': dias,
    }

    # "Foco de agora": no máximo 3 matérias que não estão em dia, da mais urgente
    # para a menos urgente; dentro da mesma situação, a prova mais próxima vem primeiro.
    pendentes = sorted(
        [m for m in materias if m['situacao'] != 'em_dia'],
        key=lambda m: (SITUACOES.index(m['situacao']), m['data_prova'] or '9999'))

    # Últimos estudos registrados (de qualquer matéria), para o aluno ver o que fez
    recentes = db.execute('''
        SELECT e.id, e.data, e.assunto, e.minutos, e.exercicios, e.acertos,
               m.id AS materia_id, m.nome AS materia
        FROM estudos e JOIN materias m ON m.id = e.materia_id
        WHERE e.usuario_id = ?
        ORDER BY e.data DESC, e.id DESC LIMIT 4''', (usuario_id,)).fetchall()

    return render_template("painel.html", materias=materias, foco=pendentes[:3],
                           mais_pendentes=len(pendentes) - 3, resumo=resumo, recentes=recentes)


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
