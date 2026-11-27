# StudyPlan

Projeto das disciplinas de Laboratório de Programação III e Interação Humano-Computador — CESMAC, Sistemas de Informação (2026.2).

O StudyPlan é um site open source para alunos se organizarem. O aluno cria a conta, cadastra as
matérias com a data da prova, registra cada sessão de estudo (tempo, exercícios feitos e acertos)
e vê no painel o que precisa revisar antes das provas.

## Tecnologias

- **Backend:** Python + Flask 3 (rotas, sessão, validação)
- **Banco de dados:** SQLite com o módulo nativo `sqlite3` (sem ORM)
- **Frontend:** templates Jinja2 + Bootstrap 5 e Bootstrap Icons (CDN) + CSS próprio
- **Autenticação:** `session` do Flask (cookie assinado), senha com hash (Werkzeug), token CSRF
- **Configuração:** `.env` com python-dotenv

## Como rodar (Windows)

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
flask --app main run --debug
```

Depois abra http://127.0.0.1:5000 no navegador.

O banco `studyplan.db` é criado sozinho na primeira vez, já com uma **conta de demonstração**:

| E-mail | Senha |
|---|---|
| `demo@studyplan.com` | `demo123` |

Para começar do zero, pare o servidor e apague o arquivo `studyplan.db`.

## Funcionalidades

| Área | O que faz |
|---|---|
| Conta | Criar conta, entrar, sair e ver o perfil |
| Matérias | Listar, cadastrar, editar e excluir (com confirmação) |
| Estudos | Registrar e excluir estudos de cada matéria |
| Painel | Tempo total, acerto geral, próxima prova e tabela "O que revisar" |
| Segurança | Cada aluno só vê os próprios dados; páginas internas exigem login |

## Páginas

| Página | Endereço | Precisa de login |
|---|---|---|
| Início | `/` | Não |
| Sobre | `/sobre` | Não |
| Criar conta | `/cadastro` | Não |
| Entrar | `/entrar` | Não |
| Sair | `/sair` (POST) | Sim |
| Meu perfil | `/perfil` | Sim |
| Painel | `/painel` | Sim |
| Minhas matérias | `/materias` | Sim |
| Nova matéria | `/materias/nova` | Sim |
| Detalhe da matéria | `/materia/<id>` | Sim |
| Editar matéria | `/materia/<id>/editar` | Sim |
| Registrar estudo | `/registrar` | Sim |

## Documentação

| Documento | Conteúdo |
|---|---|
| [`docs/prd/`](docs/prd/studyplan-prd-2026-11-27.md) | PRD: requisitos do produto, regras de negócio e status |
| [`docs/autenticacao-sessions-cookies.md`](docs/autenticacao-sessions-cookies.md) | Como funciona o login com sessions + cookie |
| [`docs/ihc/`](docs/ihc/README.md) | Teste de usabilidade (fluxo, roteiro, SUS, resultados) e avaliação heurística |
| [`AGENTS.md`](AGENTS.md) | Instruções para o agente de IA que ajuda no desenvolvimento |
| [`.agents/skills/`](.agents/skills) | Skills usadas no desenvolvimento com IA |
| [`.agents/rules/`](.agents/rules) | Regras que o agente segue sempre |

## Estrutura

```
main.py                     configuração, banco SQLite, sessão e rotas
templates/base.html         estrutura comum a todas as páginas
templates/_partials/        menu, rodapé, avisos (flash), erro de formulário e selo de situação
templates/home.html         página inicial
templates/about.html        página Sobre
templates/cadastro.html     criar conta
templates/entrar.html       entrar (e-mail e senha)
templates/perfil.html       dados da conta e botão Sair
templates/painel.html       resumo dos estudos e o que revisar
templates/materias.html     tabela com as matérias e o aproveitamento
templates/materia.html      detalhe da matéria com o histórico de estudos
templates/materia_form.html cadastrar e editar matéria
templates/registrar.html    formulário para registrar um estudo
templates/erro.html         páginas de erro (404 e 400)
static/css/style.css        cores e estilos próprios
static/js/script.js         confirmação de exclusão, "Salvando..." e conferência de acertos
static/img/logo.svg         logo do StudyPlan
docs/                       PRD, autenticação e IHC
.agents/                    skills e rules dos agentes de IA
.env.example                modelo das variáveis de ambiente
```

## Licença

Código aberto sob a licença MIT (veja o arquivo `LICENSE`).
