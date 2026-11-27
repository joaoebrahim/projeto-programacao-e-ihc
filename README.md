# StudyPlan

Projeto das disciplinas de Laboratório de Programação III e Interação Humano-Computador — CESMAC, Sistemas de Informação (2026.2).

O StudyPlan é um site open source para alunos se organizarem. O aluno cria a conta, cadastra as
matérias com a data da prova, registra cada sessão de estudo (tempo, exercícios feitos e acertos)
e vê no painel o que precisa revisar antes das provas.

As matérias vêm de um catálogo com 153 opções (de Cálculo a Direito Civil, de Anatomia a Redação),
mas o aluno pode adicionar qualquer outra digitando o nome.

## Tecnologias

- **Backend:** Python + Flask 3 (rotas, sessão, validação)
- **Banco de dados:** SQLite com o módulo nativo `sqlite3` (sem ORM)
- **Frontend:** templates Jinja2 + Bootstrap 5 e Bootstrap Icons (CDN) + CSS próprio (design system em `static/css/style.css`, fontes Space Grotesk e Inter)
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
| Conta | Criar conta (já entra direto), entrar, sair, ver o perfil e ver um exemplo pronto |
| Matérias | Catálogo com 153 matérias em 9 áreas ou qualquer nome; editar e excluir |
| Estudos | Registrar (horas + minutos, atalhos Hoje/Ontem), editar e excluir |
| Painel | "O que faço agora?": contagem regressiva da prova, últimos 7 dias, foco de agora (3 matérias com o pior assunto) e últimos estudos |
| Minhas matérias | "Como está cada matéria?": cartões com filtro por situação |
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
| Adicionar matéria (catálogo) | `/materias/nova` | Sim |
| Detalhe da matéria | `/materia/<id>` | Sim |
| Editar matéria | `/materia/<id>/editar` | Sim |
| Registrar estudo | `/registrar` | Sim |
| Editar estudo | `/estudo/<id>/editar` | Sim |
| Ver um exemplo pronto | `/demo` (POST) | Não |

## Documentação

| Documento | Conteúdo |
|---|---|
| [`docs/prd/`](docs/prd/studyplan-prd-2026-11-27.md) | PRD: requisitos do produto, regras de negócio e status |
| [`docs/autenticacao-sessions-cookies.md`](docs/autenticacao-sessions-cookies.md) | Como funciona o login com sessions + cookie |
| [`docs/analise-funcionalidades.md`](docs/analise-funcionalidades.md) | Análise de todas as funcionalidades e o refinamento de design e textos |
| [`docs/ihc/`](docs/ihc/README.md) | Teste de usabilidade (fluxo, roteiro, SUS, resultados) e avaliação heurística |
| [`AGENTS.md`](AGENTS.md) | Instruções para o agente de IA que ajuda no desenvolvimento |
| [`.agents/skills/`](.agents/skills) | Skills usadas no desenvolvimento com IA |
| [`.agents/rules/`](.agents/rules) | Regras que o agente segue sempre |

## Estrutura

```
main.py                     configuração, banco SQLite, sessão e rotas
catalogo.py                 catálogo de matérias por área (sugestões do formulário)
templates/base.html         estrutura comum a todas as páginas
templates/_partials/        menu, rodapé, avisos, erro de formulário, selo, legenda e barra de acerto
templates/home.html         página inicial
templates/about.html        página Sobre
templates/cadastro.html     criar conta
templates/entrar.html       entrar (e-mail e senha)
templates/perfil.html       dados da conta e botão Sair
templates/painel.html       resumo dos estudos e o que revisar
templates/materias.html     tabela com as matérias e o aproveitamento
templates/materia.html      detalhe da matéria com o histórico de estudos
templates/materia_form.html adicionar (com catálogo) e editar matéria
templates/registrar.html    registrar e editar um estudo
templates/erro.html         páginas de erro (404 e 400)
static/css/style.css        cores e estilos próprios
static/js/script.js         confirmação, mostrar senha, Hoje/Ontem, total do tempo e "Salvando..."
static/img/logo.svg         logo do StudyPlan
docs/                       PRD, autenticação e IHC
.agents/                    skills e rules dos agentes de IA
.env.example                modelo das variáveis de ambiente
```

## Licença

Código aberto sob a licença MIT (veja o arquivo `LICENSE`).
