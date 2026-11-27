# StudyPlan

**Pare de estudar no escuro.** O StudyPlan é um site gratuito e de código aberto em que a pessoa monta o seu plano de estudos, anota cada estudo em menos de um minuto e vê qual matéria e qual assunto precisam de revisão, antes da prova.

Projeto das disciplinas de **Laboratório de Programação III** e **Interação Humano-Computador** — CESMAC · Sistemas de Informação · 2026.2
Autor: **João Ebrahim**

![Página inicial do StudyPlan](docs/img/01-inicio.png)

---

## Entrega: onde está cada requisito

### Laboratório de Programação III

| Requisito pedido | Onde está | Resumo |
|------------------|-----------|--------|
| **Backend**: funcionalidades do projeto (Flask) | [`main.py`](main.py), [`catalogo.py`](catalogo.py) | Flask 3 com banco SQLite (`sqlite3` nativo, sem ORM): cadastro e login, CRUD de matérias e de estudos, painel calculado, validação no servidor, autorização por dono e páginas de erro. |
| **DOC**: PRD do produto em `/docs` | [`docs/prd/studyplan-prd-2026-11-27.md`](docs/prd/studyplan-prd-2026-11-27.md) | Visão, problema e público, requisitos com ID, prioridade e status, regras de negócio, requisitos não funcionais, fora do escopo e métricas. |
| **DOC**: skills de desenvolvimento web com IA em `.agents` | [`.agents/skills/`](.agents/skills), [`.agents/rules/`](.agents/rules), [`AGENTS.md`](AGENTS.md) | 5 skills (ambiente Flask, autenticação com sessão, testes WCAG, teste de usabilidade, engenharia de prompt), 4 rules (stack, servidor Flask, templates Jinja2, acessibilidade) e o `AGENTS.md` com papel, estrutura, comandos e limites do agente. |
| **Frontend**: integrado ao backend com linguagem de template (Bootstrap + Jinja2) | [`templates/`](templates), [`static/`](static) | Jinja2 com herança (`base.html`), partials, filtros próprios e mensagens flash; Bootstrap 5 + design system próprio (`static/css/style.css`). |
| **Autenticação**: explicar sessions + cookie | [`docs/autenticacao-sessions-cookies.md`](docs/autenticacao-sessions-cookies.md) | Do login ao logout passo a passo, sessão do Flask × express-session, um cookie real decodificado, flags HttpOnly/SameSite/Secure, hash de senha e token CSRF. |

### Interação Humano-Computador

| Requisito pedido | Onde está | Resumo |
|------------------|-----------|--------|
| **Definir 1 fluxo** | [`docs/ihc/09-pesquisa-teste-de-fluxo.md`](docs/ihc/09-pesquisa-teste-de-fluxo.md), seção 1 | Fluxo "primeiro uso: do cadastro ao que revisar", tela a tela (E1 a E10), com pré-condições e critério de sucesso. |
| **Pesquisa com no mínimo 3 grupos** | [`docs/ihc/09-pesquisa-teste-de-fluxo.md`](docs/ihc/09-pesquisa-teste-de-fluxo.md), seções 2 a 4 | 3 grupos × 3 participantes (teste multi-persona), com protocolo, roteiro, registro por etapa, falas, notas de 1 a 5 e SUS. |
| **Documentar** | [`docs/ihc/`](docs/ihc/README.md) | Comparação entre os grupos, 14 melhorias priorizadas e status de cada uma, avaliação heurística (Nielsen), conferência WCAG 2.1 AA e kit para repetir o teste com pessoas reais. |
| **Melhorias aplicadas a partir da pesquisa** | [`docs/analise-funcionalidades.md`](docs/analise-funcionalidades.md) | Antes e depois de cada funcionalidade, 12 de 14 melhorias implementadas, Painel × Matérias sem redundância, paleta e copy justificadas, motion acessível. |

Roteiro da apresentação: [`docs/apresentacao.md`](docs/apresentacao.md)

---

## Como rodar (Windows)

### Jeito mais fácil: um clique

1. Instale o [Python](https://www.python.org/downloads/) marcando **"Add Python to PATH"**.
2. Baixe o projeto: botão verde **Code → Download ZIP** no GitHub (e extraia a pasta) ou `git clone https://github.com/joaoebrahim/projeto-programacao-e-ihc.git`.
3. Dê dois cliques em **`iniciar.bat`**.

Na primeira vez ele cria o ambiente e instala as dependências. Depois só liga o site e abre o navegador em http://127.0.0.1:5000.

### Pelo terminal

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
flask --app main run --debug
```

Abra http://127.0.0.1:5000 no navegador. (Linux/Mac: `source .venv/bin/activate` e `cp .env.example .env`.)

### Conta de demonstração

O banco `studyplan.db` é criado sozinho na primeira vez, já com uma conta cheia de dados:

| E-mail | Senha |
|---|---|
| `demo@studyplan.com` | `demo123` |

Também dá para clicar em **Ver um exemplo pronto** na página inicial. Para começar do zero, pare o site e apague o arquivo `studyplan.db`.

---

## Telas

| Painel ("o que eu faço agora?") | Minhas matérias ("como está cada matéria?") |
|---|---|
| ![Painel](docs/img/03-painel.png) | ![Minhas matérias](docs/img/04-minhas-materias.png) |

| Registrar estudo | Adicionar matéria (catálogo) |
|---|---|
| ![Registrar estudo](docs/img/06-registrar-estudo.png) | ![Adicionar matéria](docs/img/07-adicionar-materia-catalogo.png) |

| Detalhe da matéria | Criar conta | Celular |
|---|---|---|
| ![Detalhe](docs/img/05-detalhe-materia.png) | ![Criar conta](docs/img/02-criar-conta.png) | ![Painel no celular](docs/img/08-painel-celular.png) |

---

## Funcionalidades

| Área | O que faz |
|---|---|
| Conta | Criar conta (já entra direto), entrar, sair, ver o perfil e ver um exemplo pronto |
| Matérias | Catálogo com 153 matérias em 9 áreas ou qualquer outro nome; editar e excluir (com confirmação) |
| Estudos | Registrar (horas + minutos, atalhos Hoje/Ontem), editar e excluir |
| Painel | Contagem regressiva da prova, últimos 7 dias, foco de agora (3 matérias com o pior assunto), seu plano e últimos estudos |
| Minhas matérias | Cartões de todas as matérias com filtro por situação (Revisar, Atenção, Em dia, Sem exercícios, Sem estudos) |
| Segurança | Senha com hash, sessão em cookie HttpOnly + SameSite, token CSRF, cada aluno só vê os próprios dados |
| Acessibilidade | WCAG 2.1 AA: contraste conferido, uso pelo teclado, foco visível, área de toque de 44 px, animação desligada com "reduzir movimento" |

## Rotas

| Página | Endereço | Precisa de login |
|---|---|---|
| Início | `/` | Não |
| Sobre | `/sobre` | Não |
| Criar conta | `/cadastro` | Não |
| Entrar | `/entrar` | Não |
| Ver um exemplo pronto | `/demo` (POST) | Não |
| Sair | `/sair` (POST) | Sim |
| Meu perfil | `/perfil` | Sim |
| Painel | `/painel` | Sim |
| Minhas matérias | `/materias` (filtro: `?situacao=revisar`) | Sim |
| Adicionar matéria | `/materias/nova` | Sim |
| Detalhe da matéria | `/materia/<id>` | Sim |
| Editar / excluir matéria | `/materia/<id>/editar` · `/materia/<id>/excluir` (POST) | Sim |
| Registrar estudo | `/registrar` | Sim |
| Editar / excluir estudo | `/estudo/<id>/editar` · `/estudo/<id>/excluir` (POST) | Sim |

## Desenvolvimento com IA

O projeto foi desenvolvido com apoio de agentes de IA, seguindo as aulas de **Engenharia de Prompt** e **Antigravity**:

- **[`AGENTS.md`](AGENTS.md)** explica ao agente quem ele é, a stack, onde ler e onde escrever, os comandos permitidos e os limites (sempre / pergunte antes / nunca).
- **Rules** ([`.agents/rules/`](.agents/rules)) são restrições sempre ativas: a stack do projeto, as convenções do Flask e do Jinja2 e o checklist de acessibilidade.
- **Skills** ([`.agents/skills/`](.agents/skills)) explicam como fazer uma tarefa específica, acionadas quando ela aparece:

| Skill | Para quê |
|-------|----------|
| `flask-dev-environment` | Subir e depurar o ambiente local |
| `flask-auth-sessions` | Implementar e revisar login com sessão, hash e CSRF |
| `wcag-21-aa-testing` | Checklist de acessibilidade WCAG 2.1 AA |
| `teste-usabilidade-ihc` | Planejar, aplicar e documentar teste de usabilidade e SUS |
| `engenharia-de-prompt` | Escrever prompts claros (papel, tarefa, contexto, formato, restrições) |

## Documentação completa

| Documento | Conteúdo |
|---|---|
| [`docs/prd/`](docs/prd/studyplan-prd-2026-11-27.md) | PRD: requisitos, regras de negócio e status |
| [`docs/autenticacao-sessions-cookies.md`](docs/autenticacao-sessions-cookies.md) | Como funciona o login com sessions + cookie |
| [`docs/ihc/`](docs/ihc/README.md) | Fluxo, pesquisa com 3 grupos, kit do teste presencial, SUS e avaliação heurística |
| [`docs/analise-funcionalidades.md`](docs/analise-funcionalidades.md) | Análise de cada funcionalidade e as decisões de design, copy e motion |
| [`docs/apresentacao.md`](docs/apresentacao.md) | Roteiro da apresentação e perguntas prováveis |

## Estrutura

```
main.py                     configuração, banco SQLite, sessão e todas as rotas
catalogo.py                 catálogo de matérias por área (sugestões do formulário)
iniciar.bat                 liga o site com um clique no Windows
templates/base.html         estrutura comum a todas as páginas
templates/_partials/        menu, rodapé, avisos, erro de formulário, selo, legenda, barra de acerto
templates/home.html         página inicial (com motion)
templates/painel.html       "o que eu faço agora?"
templates/materias.html     "como está cada matéria?" (cartões com filtro)
templates/materia.html      detalhe da matéria com o histórico de estudos
templates/materia_form.html adicionar (com catálogo) e editar matéria
templates/registrar.html    registrar e editar um estudo
templates/cadastro.html     criar conta
templates/entrar.html       entrar
templates/perfil.html       dados da conta e botão Sair
templates/about.html        página Sobre
templates/erro.html         páginas de erro (404 e 400)
static/css/style.css        design system (cores, tipografia, cartões, formulários)
static/css/motion.css       animações da página inicial
static/js/script.js         confirmação, mostrar senha, Hoje/Ontem, total do tempo, "Salvando..."
static/js/motion.js         animações da página inicial (respeita "reduzir movimento")
docs/                       PRD, autenticação, IHC, análise, apresentação e imagens
.agents/                    skills e rules dos agentes de IA
.env.example                modelo das variáveis de ambiente
```

## Tecnologias

Python 3.12+ · Flask 3 · Jinja2 · SQLite (`sqlite3`) · Werkzeug (hash de senha) · python-dotenv · Bootstrap 5 · Bootstrap Icons · Google Fonts (Space Grotesk e Inter)

## Licença

Código aberto sob a licença MIT (veja o arquivo [`LICENSE`](LICENSE)).
