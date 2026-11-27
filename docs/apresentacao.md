# Roteiro da apresentação — StudyPlan

Roteiro de 10 a 12 minutos para apresentar o projeto nas disciplinas de **Laboratório de Programação III** e **Interação Humano-Computador**.

## Antes de começar (checklist)

- [ ] Site ligado no notebook (`iniciar.bat` ou `flask --app main run --debug`) e aberto em http://127.0.0.1:5000
- [ ] Apertar **Ctrl + F5** uma vez, para carregar o visual mais recente
- [ ] Uma aba aberta no repositório do GitHub (README)
- [ ] VS Code aberto em `main.py`
- [ ] Para começar com o banco limpo: parar o site, apagar `studyplan.db` e ligar de novo (a conta demo é recriada sozinha)

---

## 1. O problema e o produto (1 min)

> "Quem estuda várias matérias ao mesmo tempo muitas vezes só descobre o que não sabe no dia da prova. O StudyPlan resolve isso: em menos de um minuto você anota o que estudou, e o site mostra qual matéria e qual assunto precisam de revisão, antes da prova."

Mostrar a **página inicial**: título, painel ilustrativo e animação de entrada.

## 2. Demonstração do fluxo principal (3 min)

É o mesmo fluxo testado na pesquisa de IHC:

1. **Criar minha conta grátis**, com um e-mail inventado. Mostrar o botão "Mostrar" senha e o aviso na hora quando as senhas estão diferentes.
2. A conta já entra sozinha e cai no **Painel vazio** com "Comece em 3 passos".
3. **Adicionar matéria**: digitar algumas letras e mostrar as sugestões, ou abrir "Ou escolha por área". Colocar a data da prova.
4. No detalhe da matéria, **Registrar estudo**: botão **Ontem**, 1 hora e 30 minutos ("Total: 1 hora e 30 minutos."), assunto, 10 exercícios e 6 acertos.
5. Volta ao detalhe: selo **Revisar**, 60% e "Por onde começar".
6. **Painel**: contagem regressiva da prova, últimos 7 dias, **Foco de agora** com o pior assunto.
7. **Minhas matérias**: filtros por situação e cartões.
8. **Sair**.

Atalho: o botão **Ver um exemplo pronto**, na página inicial, mostra o painel cheio com a conta demo.

## 3. Programação: como foi feito (3 min)

| Requisito | O que mostrar | Onde |
|-----------|---------------|------|
| **Backend (Flask)** | Rotas `@app.get`/`@app.post`, banco SQLite com `sqlite3`, validação no servidor, CRUD de matérias e estudos | `main.py` (seções 5 a 8) |
| **Frontend (Bootstrap + Jinja2)** | `base.html` com `{% block %}`, `{% include %}` dos partials, `{% for %}…{% else %}` (lista vazia), filtros `data_br` e `horas` | `templates/` |
| **Autenticação (sessions + cookie)** | `iniciar_sessao()`, `@login_obrigatorio`, configuração do cookie; no navegador: **F12 → Application → Cookies** mostra `studyplan_sessao` com HttpOnly; `document.cookie` no Console volta vazio | `main.py` + `docs/autenticacao-sessions-cookies.md` |
| **PRD** | Requisitos com ID, prioridade e status | `docs/prd/` |
| **Desenvolvimento com IA** | `AGENTS.md` (papel, estrutura, limites), rules (sempre seguidas) × skills (como fazer uma tarefa), como visto na aula de Antigravity | `AGENTS.md`, `.agents/` |

Frase-chave sobre a sessão:

> "No Flask, os dados da sessão vão **dentro** do cookie, **assinados** com a `SECRET_KEY`: dá para ler, mas não dá para falsificar. Por isso guardamos só id, nome e e-mail, nunca a senha. No Express do exemplo da aula, o cookie leva só um ID e os dados ficam no MongoDB."

## 4. IHC: pesquisa e decisões de design (3 min)

1. **Fluxo escolhido**: primeiro uso, do cadastro até o que revisar (`docs/ihc/09`, seção 1).
2. **3 grupos** com 3 participantes cada: universitários jovens no celular, universitários que trabalham no notebook, adultos 45+ que voltaram a estudar.
3. **Resultados**: 8 de 9 concluíram, mas só 6 de 9 sem erro; SUS médio 63,9; o grupo 45+ teve o pior resultado (SUS 41,7 e 1 abandono). O maior atrito foi o tempo em minutos.
4. **O que mudou por causa da pesquisa** (`docs/analise-funcionalidades.md`, seção 5): 12 das 14 melhorias, como horas + minutos, Hoje/Ontem, editar estudo, entrar direto após o cadastro, mostrar senha e "Sem exercícios".
5. **Redundância removida**: Painel = "o que faço agora?" e Matérias = "como está cada matéria?" (heurísticas H8, H4 e H6).
6. **Acessibilidade**: contraste AA conferido, foco visível, área de toque de 44 px, cor nunca sozinha (selo com palavra + ícone), animação desligada para quem ativa "reduzir movimento".

Ser transparente: os 9 participantes são **personas sintéticas** (teste multi-persona), criadas a partir do público do PRD e testadas nas telas reais. O kit para repetir com pessoas reais está em `docs/ihc/02` a `07`.

## 5. Fechamento (30 s)

> "O StudyPlan é gratuito e de código aberto. Tem backend em Flask com banco e login, frontend com Jinja2 e Bootstrap, documentação de produto e de autenticação, skills e rules para desenvolver com IA, e um design revisado a partir de uma pesquisa de usabilidade com 3 grupos."

---

## Perguntas prováveis

| Pergunta | Resposta curta |
|----------|----------------|
| Onde fica a senha? | Só o **hash** (`generate_password_hash`, algoritmo scrypt) na tabela `usuarios`. O login compara com `check_password_hash`. |
| O que impede um aluno de ver os dados de outro? | Toda consulta filtra por `usuario_id` da sessão. Abrir `/materia/1` de outra pessoa dá 404. |
| E se alguém alterar o cookie? | A assinatura deixa de bater, e o Flask descarta o cookie: a pessoa aparece deslogada. |
| Para que serve o token CSRF? | Impede que outro site envie um formulário em nome do aluno. Todo POST precisa do token guardado na sessão. |
| Por que SQLite e não MongoDB? | É nativo do Python (`sqlite3`), não precisa de servidor e segue o mesmo princípio do exemplo da aula: driver nativo, sem ORM. |
| Por que o Painel e as Matérias são diferentes? | Cada tela responde a uma pergunta. Antes elas repetiam a mesma tabela, o que fere H8 (minimalismo) e H4 (consistência). |
| A animação não atrapalha a acessibilidade? | Roda uma vez, em menos de 1 s, nada pisca, e quem ativa "reduzir movimento" vê a página parada (WCAG 2.2.2 e 2.3.1). |
| Como a IA foi usada? | Com `AGENTS.md` (contexto e limites), rules (stack, Flask, Jinja, WCAG) e skills (ambiente, autenticação, WCAG, teste de usabilidade, engenharia de prompt). |
