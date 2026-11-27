# Documentação de Pesquisa e Teste de Fluxo

**Projeto:** StudyPlan — Laboratório de Programação III + Interação Humano-Computador (CESMAC, 2026.2)
**Autor:** João Ebrahim
**Data da execução:** 27/11/2026
**Versão do sistema avaliada:** commit `aa43bf4` (Flask + Jinja2 + Bootstrap 5 + SQLite)
**Método:** teste de usabilidade moderado por **simulação com usuários sintéticos (teste multi-persona)** — 3 grupos × 3 participantes = 9 perfis.

> **Natureza da pesquisa.** Os 9 participantes deste documento são **personas sintéticas** criadas a partir do público-alvo do PRD (`docs/prd/`). Cada sessão foi simulada percorrendo as telas reais da versão `aa43bf4`, com os textos, botões, validações e mensagens exatamente como estão no código (`templates/` e `main.py`). Os comportamentos foram derivados do perfil de cada persona e do que a interface realmente permite ou bloqueia. Os nomes são fictícios. Os resultados servem para levantar hipóteses de problemas e priorizar melhorias. Eles devem ser confirmados com pessoas reais usando o kit presencial (`02` a `07` desta pasta).

---

## 1. Definição do Fluxo Escolhido

### 1.1 Fluxo: "Primeiro uso — do cadastro ao que revisar"

O fluxo vai da tela inicial até o aluno saber **qual matéria precisa revisar** e **quando é a próxima prova**. No caminho ele cria a conta, entra, cadastra uma matéria, registra um estudo e, no fim, sai da conta.

### 1.2 Por que este fluxo é crítico

1. **É a proposta de valor inteira do produto.** O PRD define o StudyPlan como "registrar um estudo em menos de um minuto e ver, em palavras (Revisar, Atenção, Em dia), onde focar". Se o primeiro uso falha, o aluno não chega a ver esse valor.
2. **Passa por todas as camadas do sistema:** autenticação com sessão (requisitos AUTH), cadastro de dados (MAT), o formulário mais complexo do site (EST) e o painel calculado (PAI).
3. **Concentra as telas com mais chance de erro:** três formulários com validação (Criar conta, Nova matéria, Registrar estudo) e uma conversão mental (tempo em minutos).
4. **É feito uma única vez e sem ajuda.** Ninguém lê manual para criar conta em um site de estudos. Se a pessoa trava aqui, ela abandona o site.

### 1.3 Objetivo do fluxo (do ponto de vista do usuário)

"Quero guardar o que estudei de uma matéria e descobrir o que preciso revisar antes da prova."

### 1.4 Pré-condições

| # | Pré-condição |
|---|--------------|
| PC1 | Servidor rodando (`flask --app main run --debug`) em `http://127.0.0.1:5000`. |
| PC2 | Banco `studyplan.db` recriado do zero antes de cada sessão (só a conta demo existe). |
| PC3 | Participante **sem conta** no StudyPlan e sem ter visto o site antes. |
| PC4 | Navegador em janela anônima (sem cookie de sessão anterior). |
| PC5 | Dispositivo conforme o grupo: celular (Chrome Android, 390 px) ou notebook (Chrome Windows, 1366 px, com mouse). |
| PC6 | Data do sistema: 27/11/2026 ("ontem" = 26/11/2026). |

### 1.5 Critério de sucesso

O fluxo é considerado **concluído com sucesso** quando todas as condições abaixo são verdadeiras:

1. A conta foi criada e o participante entrou com **a própria conta** (não com a conta demo).
2. Existe a matéria **Matemática** com prova em **15/12/2026**.
3. Existe **1 estudo** em Matemática com: data **26/11/2026**, tempo **90 min**, assunto **Frações**, **10** exercícios feitos e **6** certos.
4. O participante diz em voz alta que precisa revisar **Matemática** e que a próxima prova é em **15/12/2026**.
5. O participante saiu da conta (botão **Sair**).

Classificação usada em cada sessão:

| Resultado | Definição |
|-----------|-----------|
| **Concluiu sem erro** | Cumpriu os 5 critérios, com os dados finais corretos. |
| **Concluiu com erro** | Chegou ao fim, mas algum dado salvo ficou errado (data, tempo etc.) e não foi corrigido. |
| **Abandonou** | Desistiu ou ficou mais de 5 minutos sem avançar numa mesma tela. |

### 1.6 Passo a passo detalhado (caminho ideal, tela a tela)

| Passo | Tela (rota · template) | O que o usuário vê | Ação esperada | Resultado do sistema |
|-------|------------------------|--------------------|---------------|----------------------|
| **E1** | Início (`/` · `home.html`) | Faixa azul "StudyPlan: organize os seus estudos", botões **Criar conta grátis** e **Como funciona**; no menu, **Entrar** e **Criar conta**. | Clicar em **Criar conta grátis** (ou **Criar conta** no menu). | Abre `/cadastro`. |
| **E2** | Criar conta (`/cadastro` · `cadastro.html`) | Campos **Nome**, **E-mail**, **Senha** (dica "Pelo menos 6 caracteres."), **Confirmar senha** (dica "Digite a mesma senha de novo."). Botão **Criar conta**. | Preencher os 4 campos e clicar em **Criar conta**. | Validação no servidor. Se der certo: redireciona para `/entrar` com o aviso verde "Conta criada! Agora é só entrar com o seu e-mail e senha.". Se der erro: caixa vermelha no topo do formulário. Nome e e-mail continuam preenchidos, as senhas são apagadas. |
| **E3** | Entrar (`/entrar` · `entrar.html`) | E-mail já preenchido, cursor no campo **Senha**, botão **Entrar**. Abaixo do cartão: "Quer só conhecer? Use a conta de demonstração: demo@studyplan.com e senha demo123." | Digitar a senha e clicar em **Entrar**. | Cria a sessão (cookie `studyplan_sessao`) e abre `/painel` com o aviso "Bem-vindo(a), <primeiro nome>!". |
| **E4** | Painel vazio (`/painel` · `painel.html`) | "Olá, <nome>!" e o cartão "Vamos começar?" com 3 passos numerados e o botão **Cadastrar a primeira matéria**. O menu mostra Painel, Matérias, **Registrar estudo**, Sobre, <nome> e Sair. | Clicar em **Cadastrar a primeira matéria**. | Abre `/materias/nova`. |
| **E5** | Nova matéria (`/materias/nova` · `materia_form.html`) | "Os campos com * são obrigatórios." **Nome da matéria \***, **Professor(a)**, **Data da próxima prova** (seletor de data, dica "Se ainda não souber, deixe em branco e preencha depois."). Botões **Cadastrar matéria** e **Cancelar**. | Nome "Matemática", data 15/12/2026 → **Cadastrar matéria**. | Abre `/materia/<id>` com o aviso "Matéria “Matemática” cadastrada.". |
| **E6** | Detalhe da matéria vazia (`/materia/<id>` · `materia.html`) | Selo **Sem registros**, título "Matemática", botões **Registrar estudo** e **Editar**. Cartões: Tempo estudado "0 min", Acerto "—", Próxima prova "15/12/2026". Histórico vazio com o botão **Registrar estudo**. No rodapé, a caixa "Excluir matéria". | Clicar em **Registrar estudo**. | Abre `/registrar?materia=<id>` com a matéria já escolhida. |
| **E7** | Registrar estudo (`/registrar` · `registrar.html`) | **Matéria \*** (já em Matemática), **Data \*** (já preenchida com **hoje**, 27/11/2026), **Tempo (minutos) \*** (dica "1 hora = 60 minutos."), **Assunto \***, **Exercícios feitos \*** (dica "Se não fez exercícios, coloque 0."), **Exercícios certos \*** (dica "Não pode ser maior que os exercícios feitos."), **Observações**. Botões **Registrar estudo** e **Limpar**. | Trocar a data para 26/11/2026, Tempo 90, Assunto "Frações", Feitos 10, Certos 6 → **Registrar estudo**. | O botão muda para "Salvando..." e volta para `/materia/<id>` com o aviso "Estudo registrado: Frações (6 de 10 certos).". |
| **E8** | Detalhe atualizado (`/materia/<id>`) | Selo **Revisar**, Tempo "1 h 30 min", Acerto "60%" e "6 de 10 exercícios". O histórico mostra a data, o assunto, o tempo, "6 de 10" e o botão **Excluir**. | Conferir e clicar em **Painel** no menu. | Abre `/painel`. |
| **E9** | Painel com dados (`/painel`) | Cartões: Tempo estudado "1 h 30 min", Acerto geral "60%", Próxima prova "15/12/2026 · Matemática". Tabela **O que revisar** com Matemática, 60% e **Revisar**. Legenda da tabela: "Matérias com acerto abaixo de 80% ou ainda sem estudos.". | Ler e responder: "Revisar Matemática; prova em 15/12/2026". | — |
| **E10** | Sair (menu · `navbar.html`) | No notebook, botão **Sair** à direita do menu. No celular, fica dentro do menu "☰". | Clicar em **Sair**. | Limpa a sessão e volta ao Início com o aviso "Você saiu da sua conta.". |

**Caminho ideal:** 9 cliques em botões/links (E1, E2, E3, E4, E5, E6, E7, E8→Painel, E10), sem contar o que se digita.
**Tempo de referência (autor, piloto no notebook):** 2 min 05 s.

---

## 2. Protocolo e Roteiro da Pesquisa

### 2.1 Objetivo da pesquisa

Verificar se pessoas de 3 perfis diferentes do público do StudyPlan conseguem completar o fluxo de primeiro uso **sozinhas, sem erro e sem abandonar**, e descobrir **onde e por que** elas travam.

### 2.2 O que está sendo validado

| # | Hipótese a validar | Telas |
|---|--------------------|-------|
| H-A | O caminho até criar a conta e entrar é óbvio. | E1–E3 |
| H-B | O usuário entende que precisa cadastrar uma matéria antes de registrar um estudo. | E4–E6 |
| H-C | Os campos do Registrar estudo são claros (data, tempo em minutos, exercícios feitos × certos). | E7 |
| H-D | O resultado é compreendido (acerto %, selo Revisar, próxima prova). | E8–E9 |
| H-E | O usuário encontra como sair da conta. | E10 |
| H-F | O usuário vê valor e usaria o site no dia a dia. | Pós-teste |

### 2.3 Tarefa entregue aos participantes

Lida em voz alta e entregue impressa, **sem dizer onde clicar**:

> "Imagine que você tem prova de **Matemática** no dia **15 de dezembro de 2026**. **Ontem** você estudou **Frações** por **uma hora e meia**, fez **10 exercícios** e acertou **6**.
> Use o site StudyPlan, que você nunca usou, para guardar essas informações. Depois me diga **qual matéria você precisa revisar** e **quando é a sua próxima prova**. Para terminar, **saia da sua conta**."

O tempo foi dito de propósito como "uma hora e meia" (e não "90 minutos"), porque o campo pede minutos e o teste precisa mostrar se essa conversão causa problema. Da mesma forma, foi dito "ontem" porque o formulário já vem com a data de hoje.

### 2.4 Regras do moderador

- Ler a tarefa uma vez e entregar o papel. Não explicar termos do site.
- Se a pessoa perguntar "onde eu clico?", responder: "Onde você acha que seria?".
- Pedir *think-aloud* ("fale o que está pensando").
- Só intervir depois de **5 minutos sem avançar** na mesma tela. Nesse caso, registrar **abandono** naquela etapa.
- Cronometrar do fim da leitura da tarefa até o clique em **Sair**.
- Anotar falas com as palavras da pessoa, entre aspas.

### 2.5 Perguntas pré-teste (contexto)

| # | Pergunta |
|---|----------|
| Q-PRE1 | Você estuda o quê hoje (curso, concurso, supletivo) e em que momento do dia? |
| Q-PRE2 | Como você organiza os seus estudos hoje? (caderno, planilha, aplicativo, nada) |
| Q-PRE3 | Qual aparelho você mais usa para a internet: celular ou computador? |
| Q-PRE4 | Já usou algum site ou aplicativo para organizar estudos? Qual? Continuou usando? |
| Q-PRE5 | Antes de uma prova, como você descobre o que precisa revisar? |

### 2.6 Perguntas durante o fluxo (neutras, só em momentos definidos)

| # | Quando perguntar | Pergunta |
|---|------------------|----------|
| Q-DUR1 | Ao chegar no Início (E1) | "O que você acha que dá para fazer neste site?" |
| Q-DUR2 | Se hesitar mais de 10 s em qualquer tela | "O que você está procurando agora?" |
| Q-DUR3 | No Registrar estudo (E7), antes de enviar | "O que essa tela está te pedindo?" |
| Q-DUR4 | No detalhe atualizado (E8) | "O que significa essa etiqueta em cima do nome da matéria?" |
| Q-DUR5 | No Painel (E9) | "O que esse número de acerto quer dizer?" |

### 2.7 Perguntas pós-teste

Escalas de **1 a 5**:

| # | Pergunta | 1 | 5 |
|---|----------|---|---|
| Q-POS1 Clareza | "As telas e os textos foram claros?" | Nada claros | Muito claros |
| Q-POS2 Confiança | "Quanto você confia que as informações ficaram salvas do jeito certo?" | Nada | Totalmente |
| Q-POS3 Facilidade | "De 1 a 5, quão fácil foi fazer a tarefa?" | Muito difícil | Muito fácil |
| Q-POS4 Intenção de uso | "Você usaria o StudyPlan para estudar de verdade?" | Com certeza não | Com certeza sim |

Perguntas abertas:

| # | Pergunta |
|---|----------|
| Q-POS5 | O que foi mais difícil ou confuso? |
| Q-POS6 | Com as suas palavras: o que quer dizer "Revisar"? |
| Q-POS7 | Se pudesse mudar uma coisa no site, o que seria? |
| Q-POS8 | Por que você usaria (ou não usaria) o site? |

Também foi aplicado o questionário **SUS** (10 perguntas, `05-questionario-sus.md`), com a nota calculada por `calcular_sus.py`.

### 2.8 Critérios avaliados

| Critério | Como foi medido |
|----------|-----------------|
| **Compreensão** | Respostas a Q-DUR4, Q-DUR5 e Q-POS6. Escala: entendeu / entendeu em parte / não entendeu. |
| **Conclusão sem erro** | Os 5 critérios do item 1.5 conferidos no banco depois de cada sessão. |
| **Pontos de atrito** | Cada hesitação de mais de 10 s, clique fora do caminho ideal, mensagem de erro exibida ou retrabalho, registrados por etapa (E1–E10). |
| **Abandono** | Desistência declarada ou mais de 5 min sem avançar na mesma tela. |
| **Tempo** | Do fim da leitura da tarefa ao clique em Sair. |
| **Percepção** | Q-POS1 a Q-POS4 (1–5) e SUS (0–100). |

Legenda usada nas tabelas por etapa: **✔** sem dificuldade · **⚠** atrito ou erro percebido e corrigido · **✖** erro não corrigido ou abandono · **—** não chegou na etapa.

---

## 3. Definição dos 3 Grupos de Pesquisa

### 3.1 Critérios de segmentação

Os grupos saem do público do PRD (seção 2: "alunos de graduação" como público principal e "quem estuda para provas ou concursos" como secundário). A segmentação cruza três variáveis que mudam a experiência no fluxo:

| Variável | Por que importa no fluxo |
|----------|--------------------------|
| **Familiaridade digital** | Define a facilidade com formulários, seletor de data, menu "☰" e mensagens de erro. |
| **Tempo disponível / contexto de estudo** | Define a tolerância a passos a mais (fazer login de novo depois do cadastro, refazer formulário). |
| **Dispositivo principal** | No celular o menu fica recolhido, o formulário é longo e o teclado cobre parte da tela. |

| Grupo | Segmento | Idade | Familiaridade digital | Dispositivo do teste |
|-------|----------|-------|-----------------------|----------------------|
| **G1** | Universitários jovens, em tempo integral (público principal) | 18–22 | Alta | Celular (Chrome Android, 390 px) |
| **G2** | Universitários que trabalham e estudam à noite | 24–38 | Média a alta (usam sistemas no trabalho) | Notebook (Chrome Windows, mouse) |
| **G3** | Adultos de 45+ que voltaram a estudar (concurso, EAD, supletivo) — público secundário | 45–60 | Baixa a média | Notebook (P7 e P8) e celular (P9, por preferência) |

### 3.2 Participantes

#### Grupo 1 — Universitários jovens (celular)

| Código | Nome fictício | Perfil | Familiaridade | Dor principal |
|--------|---------------|--------|---------------|---------------|
| P1 | **Lucas Andrade** | 19 anos, 2º período de Engenharia Civil, mora com os pais e estuda à tarde. Usa Google Agenda e já testou o Notion. | Alta (tecnologia) · média (organizar estudos) | Estuda na véspera e só descobre que não sabia o conteúdo quando vê a nota. |
| P2 | **Beatriz Moura** | 20 anos, 3º período de Enfermagem. Usa planner de papel e o app Forest para foco. Estuda lendo e fazendo resumos, quase sem exercícios. | Alta · alta | Muitas matérias de leitura (Anatomia, Farmacologia); não sabe medir se está aprendendo sem exercícios. |
| P3 | **Rafael Tenório** | 18 anos, 1º período de Sistemas de Informação. Joga online, é impaciente com cadastros. Já instalou e desinstalou 3 apps de estudo. | Muito alta · baixa | Abandona qualquer app que peça "muito cadastro" antes de mostrar algo útil. |

#### Grupo 2 — Universitários que trabalham (notebook)

| Código | Nome fictício | Perfil | Familiaridade | Dor principal |
|--------|---------------|--------|---------------|---------------|
| P4 | **Juliana Ferreira** | 29 anos, 5º período de Administração (noturno), assistente administrativa. Usa Excel o dia todo e estuda no ônibus e no intervalo. | Média-alta · média | Tempo picado; quer saber exatamente **qual assunto** estudar nos 20 minutos que sobram. |
| P5 | **Marcos Vinícius Lima** | 34 anos, 2º período de Ciências Contábeis (noturno), vendedor numa loja de móveis. Chega cansado à faculdade. Usa o sistema de vendas da loja e o WhatsApp. | Média · baixa | Não sabe por onde começar e tem pouca paciência para retrabalho. |
| P6 | **Patrícia Gomes** | 26 anos, 9º período de Direito (noturno), estagiária num escritório. Resolve muitas questões da OAB e controla os acertos numa planilha. | Alta · alta | A planilha dá trabalho; quer o percentual de acerto por matéria sem fazer fórmula. |

#### Grupo 3 — Adultos 45+ que voltaram a estudar

| Código | Nome fictício | Perfil | Familiaridade | Dor principal |
|--------|---------------|--------|---------------|---------------|
| P7 | **Sandra Regina Costa** | 52 anos, estuda para concurso de técnico administrativo da prefeitura. Usa WhatsApp e Facebook e raramente preenche cadastros na internet. | Baixa · média (tem método no caderno) | Cadernos espalhados; esquece o que já estudou e em que foi mal. |
| P8 | **José Carlos Barbosa** | 58 anos, bancário aposentado, 1º período de Gestão Pública EAD. Usa internet banking e o ambiente virtual da faculdade, com cuidado. | Média · baixa | Plataformas confusas; tem medo de clicar em algo e "estragar". |
| P9 | **Maria das Graças Silva** | 47 anos, diarista, estuda para o ENCCEJA (ensino médio). Usa só o celular, principalmente WhatsApp por áudio. | Muito baixa · baixa | Insegurança com tecnologia; costuma pedir ajuda à filha para qualquer cadastro. |

---

## 4. Execução da Pesquisa (Registro por Grupo)

### 4.1 Grupo 1 — Universitários jovens (celular)

#### Respostas pré-teste

| | P1 Lucas | P2 Beatriz | P3 Rafael |
|---|---------|------------|-----------|
| Q-PRE1 | "Engenharia Civil, estudo de tarde, quando dá." | "Enfermagem, estudo de noite depois do estágio." | "SI, primeiro período. Estudo… na semana da prova, né." |
| Q-PRE2 | "Uns lembretes no Google Agenda." | "Planner de papel e o Forest pra não pegar no celular." | "Nada. Já tentei uns apps, larguei todos." |
| Q-PRE3 | Celular | Celular | Celular (e PC para jogar) |
| Q-PRE4 | "Notion, mas dava trabalho montar." | "Forest, uso até hoje." | "Três. Pediam muita coisa antes de mostrar algo." |
| Q-PRE5 | "Quando a nota sai ruim, kkk." | "Pelo que eu acho que não lembro." | "Olho a lista de exercícios e vejo o que não sei fazer." |

#### Comportamento ao longo do fluxo

| Etapa | P1 Lucas | P2 Beatriz | P3 Rafael |
|-------|----------|------------|-----------|
| E1 Início | ✔ Tocou em **Criar conta grátis** em 4 s. Q-DUR1: "Organizar estudo e ver nota por matéria, pelo jeito." | ✔ Rolou até "Como funciona", leu os 3 passos e voltou ao botão (15 s). | ✔ Tocou em **Criar conta grátis** direto. |
| E2 Criar conta | ✔ Preencheu e enviou sem erro. | ✔ Sem erro. | ⚠ Digitou a senha "rafa1" (5 caracteres) e não leu a dica. Apareceu o erro "A senha deve ter pelo menos 6 caracteres." e os dois campos de senha ficaram vazios: "Apagou minhas senhas? Pô, tem que digitar tudo de novo." Corrigiu em 25 s. |
| E3 Entrar | ✔ Viu o e-mail preenchido e digitou a senha. | ✔ | ⚠ "Ué, acabei de criar a conta, por que tenho que entrar de novo?" Entrou em 10 s. |
| E4 Painel vazio | ✔ Leu "Vamos começar?" e tocou no botão. | ✔ | ✔ "Pelo menos ele fala o que fazer." |
| E5 Nova matéria | ✔ Usou o seletor de data do Android sem problema. | ✔ Preencheu também o professor. | ✔ |
| E6 Detalhe vazio | ✔ | ✔ | ✔ |
| E7 Registrar estudo | ✖ Preencheu tempo 90, assunto, 10 e 6 e enviou. **Não mexeu na data**, que ficou 27/11/2026 (hoje) em vez de 26/11/2026 (ontem). Q-DUR3: "Pede o que eu estudei, quanto tempo e quantas eu acertei." | ⚠ Parou no "Tempo (minutos)": "Uma hora e meia… em minutos… aqui diz 1 hora = 60, então 90." (12 s). Trocou a data para ontem. | ⚠ Digitou "1,5" no tempo. O Chrome barrou com o balão nativo "Insira um valor válido. Os dois valores válidos mais próximos são 1 e 2.". Disse: "Que isso? Ah, é em minutos." Corrigiu para 90 e trocou a data para ontem. |
| E8 Detalhe atualizado | ✔ Q-DUR4: "Revisar… quer dizer que eu fui mal, 60%." | ✔ "Ficou vermelhinho, entendi que tá ruim." | ✔ |
| E9 Painel | ⚠ Q-DUR5: "Acerto geral é de tudo ou só dessa matéria?" Depois de 8 s: "Ah, como só tem uma matéria dá no mesmo." Respondeu certo. | ✔ Respondeu certo. | ✔ Respondeu certo. |
| E10 Sair | ✔ Abriu o "☰" e tocou em Sair. | ⚠ Procurou "Sair" no topo e no rodapé por 20 s até abrir o "☰": "Escondido aqui dentro…" | ✔ |
| **Resultado** | **Concluiu com erro** (data errada) · 4 min 10 s | **Concluiu sem erro** · 5 min 05 s | **Concluiu sem erro** · 5 min 30 s |

**Exploração livre depois da tarefa (P2 Beatriz):** sem ser pedido, ela cadastrou "Anatomia" e registrou 60 min de estudo com **0 exercícios** ("eu só li e fiz resumo"). O detalhe de Anatomia mostrou **Tempo estudado "1 h"**, mas também **Acerto "—"** e o selo **Sem registros**. No painel, Anatomia apareceu em "O que revisar" como **Sem registros**. Fala: "Como assim *sem registros*? Eu acabei de registrar uma hora! Pra quem estuda lendo, o site não serve." Isso acontece porque `_partials/situacao.html` mostra "Sem registros" sempre que `exercicios == 0`, mesmo quando já há tempo de estudo.

#### Respostas pós-teste

| | P1 Lucas | P2 Beatriz | P3 Rafael |
|---|---------|------------|-----------|
| Q-POS1 Clareza | 4 | 4 | 4 |
| Q-POS2 Confiança | 4 | 4 | 4 |
| Q-POS3 Facilidade | 4 | 4 | 3 |
| Q-POS4 Intenção de uso | 4 | 3 | 3 |
| Q-POS5 Mais difícil | "Nada difícil. Só aquele acerto geral que fiquei na dúvida." *(Na conversa final o moderador mostrou que a data ficou 27/11: "Putz, nem vi que já vinha preenchido com hoje.")* | "Converter a hora em minuto. E o negócio do sem registros." | "Senha apagando, ter que entrar de novo e o tempo em minutos. Muita fricção pra começar." |
| Q-POS6 "Revisar" | "Que eu tô mal na matéria e preciso estudar de novo." | "Que o acerto tá baixo." | "Tá abaixo da média, estuda mais." |
| Q-POS7 Mudaria | "Botão de ontem na data. Eu sempre registro no dia seguinte." | "Contar quem estuda só lendo. E colocar horas e minutos separados." | "Já entrar direto depois de criar a conta. E aceitar 1h30." |
| Q-POS8 Usaria? | "Usaria, gostei de ver a porcentagem por matéria." | "Talvez. Nas matérias de cálculo sim; nas de decorar, do jeito que está, não." | "Se fosse mais rápido de registrar, sim. Pelo celular dá preguiça esse formulário comprido." |
| SUS | 80,0 | 75,0 | 70,0 |

#### Métricas do Grupo 1

| Métrica | Resultado |
|---------|-----------|
| Taxa de conclusão (chegou ao fim) | **3/3 (100%)** |
| Conclusão sem erro | **2/3 (67%)** — P1 salvou a data errada |
| Abandono | 0/3 |
| Tempo médio | 4 min 55 s (referência do autor: 2 min 05 s) |
| Facilidade média (1–5) | **3,67** |
| Clareza / Confiança / Intenção (médias) | 4,00 / 4,00 / 3,33 |
| SUS médio | **75,0** (Boa) |
| Compreensão do "Revisar" | 3/3 entenderam |
| **Principal objeção** | **Atrito para começar e registrar no celular** (re-login, senha apagada, tempo em minutos, data que já vem como hoje) e o site **não valorizar estudo sem exercícios**. |

---

### 4.2 Grupo 2 — Universitários que trabalham (notebook)

#### Respostas pré-teste

| | P4 Juliana | P5 Marcos | P6 Patrícia |
|---|-----------|-----------|-------------|
| Q-PRE1 | "Administração à noite. Estudo no ônibus e no almoço." | "Contábeis, à noite. Estudo no domingo, quando dá." | "Direito, último ano, e OAB. Estudo de manhã cedo." |
| Q-PRE2 | "Uma lista no bloco de notas do celular." | "Não organizo, vou pela matéria que tem prova." | "Planilha no Excel com as questões que acerto e erro." |
| Q-PRE3 | Celular no dia a dia, notebook em casa | Celular | Notebook |
| Q-PRE4 | "Não." | "Não." | "Qconcursos, para as questões. Organizar, só a planilha." |
| Q-PRE5 | "Vejo a matéria que tem prova primeiro." | "Pergunto pros colegas o que vai cair." | "Pela porcentagem da planilha: abaixo de 70% eu revejo." |

#### Comportamento ao longo do fluxo

| Etapa | P4 Juliana | P5 Marcos | P6 Patrícia |
|-------|------------|-----------|-------------|
| E1 Início | ✔ Clicou em **Criar conta** no menu. | ✔ Clicou em **Criar conta grátis**. Q-DUR1: "Controlar o estudo, acho." | ✔ |
| E2 Criar conta | ✔ | ✔ | ✔ |
| E3 Entrar | ✔ | ✔ "Tem que entrar de novo? Tá." | ✔ |
| E4 Painel vazio | ✔ | ⚠ Ignorou o cartão "Vamos começar?" e clicou em **Registrar estudo** no menu, porque "a tarefa é registrar o estudo". Caiu em "Primeiro cadastre uma matéria" / "Todo estudo fica dentro de uma matéria.". Disse "Ah, tá" e clicou em **Cadastrar matéria** (2 cliques a mais, 15 s). | ✔ |
| E5 Nova matéria | ⚠ Procurou onde pôr o **horário** da prova (15 s): "Não tem hora? Minha prova é às 19h." Seguiu sem horário. Digitou a data no campo como "15122026" e funcionou. | ✔ | ✔ |
| E6 Detalhe vazio | ✔ | ✔ | ✔ |
| E7 Registrar estudo | ✔ Trocou a data para ontem; 90 min sem hesitar ("hora e meia, 90"). | ⚠ Preencheu tudo certo e, ao levar o mouse ao botão, clicou em **Limpar**, que fica à direita: "No sistema da loja o Salvar fica na direita." O formulário voltou ao início, com a data de hoje e o resto vazio: "Apagou tudo! Sério?" Refez tudo (1 min 20 s a mais) e dessa vez trocou a data. | ✔ Preencheu em 35 s. Digitou o assunto "Fraçoes", sem cedilha. |
| E8 Detalhe atualizado | ✔ | ✔ Q-DUR4: "Revisar porque deu 60, abaixo da média 7." | ⚠ Viu o erro de digitação no histórico e procurou como editar: só havia o botão **Excluir**. "Não dá pra editar? Vou ter que apagar e fazer de novo por causa de um cedilha?" Deixou como estava. |
| E9 Painel | ⚠ Respondeu certo, mas: "Revisar Matemática… mas revisar o quê? Frações? O site não fala qual assunto." | ✔ | ⚠ "Qual é a regra? Abaixo de 80 é revisar?" Não achou a legenda no painel (ela só existe em **Matérias**). Respondeu certo. |
| E10 Sair | ✔ | ✔ | ✔ |
| **Resultado** | **Concluiu sem erro** · 4 min 45 s | **Concluiu sem erro** (com retrabalho) · 6 min 40 s | **Concluiu sem erro** · 2 min 50 s (o erro de digitação no assunto não faz parte dos critérios) |

#### Respostas pós-teste

| | P4 Juliana | P5 Marcos | P6 Patrícia |
|---|-----------|-----------|-------------|
| Q-POS1 Clareza | 4 | 3 | 4 |
| Q-POS2 Confiança | 4 | 3 | 4 |
| Q-POS3 Facilidade | 4 | 3 | 5 |
| Q-POS4 Intenção de uso | 4 | 3 | 4 |
| Q-POS5 Mais difícil | "Nada difícil. Senti falta da hora da prova e de saber o assunto pra revisar." | "O botão de limpar do lado. Perdi tudo. E eu fui no Registrar antes de ter matéria." | "Não poder editar o estudo. Para quem registra muita questão, isso vai acontecer toda hora." |
| Q-POS6 "Revisar" | "Que preciso estudar mais essa matéria." | "Que tá abaixo da média." | "Acerto abaixo do mínimo. Só não sei qual mínimo." |
| Q-POS7 Mudaria | "Mostrar os assuntos com acerto baixo, tipo 'Frações 60%'." | "Tirar o Limpar. Ninguém quer apagar tudo." | "Editar estudo e mostrar a regra das cores no painel. Um registro rápido de questões também." |
| Q-POS8 Usaria? | "Usaria no celular entre uma coisa e outra, se o registro fosse rápido." | "Talvez. Se lembrar de abrir." | "Usaria no lugar da planilha, se der para editar." |
| SUS | 77,5 | 60,0 | 87,5 |

#### Métricas do Grupo 2

| Métrica | Resultado |
|---------|-----------|
| Taxa de conclusão | **3/3 (100%)** |
| Conclusão sem erro | **3/3 (100%)** — P5 só conseguiu depois de refazer o formulário |
| Abandono | 0/3 |
| Tempo médio | 4 min 45 s |
| Facilidade média (1–5) | **4,00** |
| Clareza / Confiança / Intenção (médias) | 3,67 / 3,67 / 3,67 |
| SUS médio | **75,0** (Boa) |
| Compreensão do "Revisar" | 3/3 entenderam (P6 não soube a regra) |
| **Principal objeção** | **Eficiência e controle:** perda de dados no **Limpar**, sem **edição de estudo** e o painel diz *qual matéria* mas não *qual assunto* revisar. |

---

### 4.3 Grupo 3 — Adultos 45+ que voltaram a estudar

#### Respostas pré-teste

| | P7 Sandra | P8 José Carlos | P9 Maria das Graças |
|---|----------|----------------|---------------------|
| Q-PRE1 | "Concurso da prefeitura. Estudo de manhã, depois que todo mundo sai." | "Gestão Pública a distância. Estudo à tarde." | "Tô fazendo o ENCCEJA pra terminar o ensino médio. Estudo de noite." |
| Q-PRE2 | "Caderno. Um pra cada matéria." | "Anoto na agenda de papel." | "Num caderno que minha filha me deu." |
| Q-PRE3 | Celular, mas no computador "enxergo melhor" | Computador | Celular |
| Q-PRE4 | "Não." | "Só o ambiente da faculdade, que é bem confuso." | "Não, nunca." |
| Q-PRE5 | "Faço simulado e vejo onde errei mais." | "Releio tudo." | "Peço pra minha filha me fazer pergunta." |

#### Comportamento ao longo do fluxo

| Etapa | P7 Sandra | P8 José Carlos | P9 Maria das Graças |
|-------|-----------|----------------|---------------------|
| E1 Início | ⚠ Hesitou 20 s entre **Entrar** e **Criar conta**: "Entrar não é a mesma coisa que criar? Eu nunca entrei aqui." Escolheu **Criar conta**. | ✔ Leu a página inteira antes (40 s) e clicou em **Criar conta grátis**. Q-DUR1: "Parece um caderno de estudos no computador." | ✔ Tocou em **Criar conta grátis**: "Grátis, né? Não vai pedir cartão?" |
| E2 Criar conta | ⚠ Digitou senhas diferentes. A caixa vermelha "As senhas não são iguais. Digite a mesma senha nos dois campos." apareceu no topo e ela demorou 10 s para notar. As senhas tinham sido apagadas: "Mas eu digitei igual… agora sumiu." Na segunda tentativa deu certo. | ✔ Leu as dicas antes de digitar. | ⚠ Errou a confirmação de senha **duas vezes**. Sem ver o que digitava (campo escondido, sem "mostrar senha"): "Mas eu digitei igual, juro." Na terceira tentativa deu certo (2 min 50 s nesta tela). |
| E3 Entrar | ⚠ **Erro grave:** leu a frase da conta de demonstração e achou que precisava usar aqueles dados. Apagou o próprio e-mail e entrou com demo@studyplan.com / demo123. Caiu num painel com "Olá, Estudante!" e 5 matérias que não eram dela: "Probabilidade? Empreendedorismo? Eu não coloquei nada disso!" Ficou 1 min 40 s confusa. Achou "Sair", voltou, clicou em **Entrar** e, relendo o aviso verde ("Conta criada!…"), entrou com o próprio e-mail. | ⚠ "Já cadastrei, por que pede a senha de novo? Será que não deu certo?" Releu o aviso verde e entrou. | ⚠ Digitou a senha devagar, conferindo letra por letra (40 s). Entrou. |
| E4 Painel vazio | ✔ "Ah, agora sim, tá vazio, é o meu." | ✔ | ✔ Leu os 3 passos em voz alta e tocou no botão. |
| E5 Nova matéria | ⚠ Clicou no ícone de calendário e passou de novembro para dezembro com a setinha (25 s): "Pronto, 15." | ✔ | ⚠ No seletor de data do Android, mexeu no ano sem querer (foi para 2025) e voltou (50 s): "Esse negócio rodou sozinho." |
| E6 Detalhe vazio | ✔ | ⚠ Viu a caixa **Excluir matéria** com borda vermelha no fim da página: "Se eu clicar errado aqui apaga tudo? Melhor nem chegar perto." Q-DUR2 respondido: "Procurando onde põe o estudo." Achou **Registrar estudo** no topo. | ✔ Tocou em **Registrar estudo** no histórico vazio. |
| E7 Registrar estudo | ✖ Para "uma hora e meia" digitou **"1:30"**. O campo numérico não aceita ":", então ficou **"130"**. Como 130 está entre 1 e 600, o site aceitou. Não trocou a data, que ficou 27/11. Q-DUR3: "Quer saber quanto tempo e quantos exercícios." | ✔ Leu "1 hora = 60 minutos" e calculou em voz alta: "Sessenta mais trinta, noventa." Trocou a data para ontem: "A senhora falou ontem, né?" | ✖ **Abandonou.** Rolou o formulário várias vezes porque o teclado cobria os campos. No tempo, digitou "1" pensando em horas; depois apagou e ficou parada: "Minutos… uma hora e meia é quantos minutos? Cem?" Também não entendeu "Exercícios feitos" e "Exercícios certos": "Certos é os que eu acertei ou os que o professor passou?" Depois de 5 min 30 s nesta tela: "Ah, isso aqui não é pra mim, eu ia ter que pedir pra minha filha." |
| E8 Detalhe atualizado | ⚠ Viu Tempo **"2 h 10 min"**: "Eu estudei uma hora e meia, por que tá duas horas e dez?" Procurou como corrigir; só achou **Excluir** e não quis apagar ("e se apagar a matéria toda?"). Deixou errado. | ⚠ Q-DUR4: "*Revisar*… é pra eu revisar o que digitei? Conferir se tá certo?" (entendeu como conferir os dados, não estudar de novo). | — |
| E9 Painel | ✔ Respondeu "Matemática, dia 15 de dezembro". Q-DUR5: "Acerto é a nota, 60." | ⚠ Q-DUR5: "Acerto geral e acerto da matéria são diferentes?" Respondeu certo a matéria e a data, mas continuou achando que "Revisar" era conferir os dados. | — |
| E10 Sair | ✔ (já sabia onde ficava por causa do erro com a conta demo) | ✔ | — |
| **Resultado** | **Concluiu com erro** (tempo 130 min e data de hoje) · 11 min 20 s | **Concluiu sem erro** · 8 min 05 s (compreensão parcial do "Revisar") | **Abandonou na E7** · 9 min 40 s |

#### Respostas pós-teste

| | P7 Sandra | P8 José Carlos | P9 Maria das Graças |
|---|----------|----------------|---------------------|
| Q-POS1 Clareza | 2 | 3 | 2 |
| Q-POS2 Confiança | 2 | 3 | 1 |
| Q-POS3 Facilidade | 2 | 3 | 1 |
| Q-POS4 Intenção de uso | 3 | 4 | 2 |
| Q-POS5 Mais difícil | "Aquela conta de demonstração me enganou. E o tempo, que ficou errado e eu não consegui arrumar." | "Entender o que era o *revisar* e aquele botão vermelho de excluir me deixou nervoso." | "A senha que não batia e os minutos. E esse monte de quadradinho pra preencher." |
| Q-POS6 "Revisar" | "Que eu fui mal e tenho que estudar de novo." | "Conferir se eu digitei certo." *(compreensão errada)* | "Não sei… olhar de novo?" *(não entendeu)* |
| Q-POS7 Mudaria | "Deixar escrever 1 hora e 30 do jeito que a gente fala. E deixar consertar." | "Explicar em palavras: *estude de novo esta matéria*. E esconder o excluir." | "Ter um olhinho pra ver a senha. E perguntar em horas." |
| Q-POS8 Usaria? | "Usaria, gosto da ideia de ver a nota de cada matéria. Mas com alguém me mostrando no começo." | "Usaria, é mais organizado que a minha agenda, se o texto for mais claro." | "Assim sozinha não. Com a minha filha, talvez." |
| SUS | 40,0 | 60,0 | 25,0 |

#### Métricas do Grupo 3

| Métrica | Resultado |
|---------|-----------|
| Taxa de conclusão | **2/3 (67%)** |
| Conclusão sem erro | **1/3 (33%)** — P7 salvou tempo e data errados |
| Abandono | **1/3 (33%)** — P9 na E7 (Registrar estudo) |
| Tempo médio (só de quem concluiu) | 9 min 43 s |
| Facilidade média (1–5) | **2,00** |
| Clareza / Confiança / Intenção (médias) | 2,33 / 2,00 / 3,00 |
| SUS médio | **41,7** (Ruim) |
| Compreensão do "Revisar" | 1/3 entendeu (P7); P8 entendeu errado; P9 não entendeu |
| **Principal objeção** | **Medo de errar e falta de jeito para corrigir:** tempo em minutos, senha sem "mostrar", conta demo na tela Entrar, nenhuma forma de editar o estudo e o termo "Revisar" ambíguo. |

---

## 5. Consolidação e Análise Comparativa

### 5.1 Tabela comparativa

| Indicador | Grupo 1 — Jovens (celular) | Grupo 2 — Trabalhadores (notebook) | Grupo 3 — 45+ | **Total (9)** |
|-----------|---------------------------|-----------------------------------|---------------|---------------|
| Concluiu o fluxo | 3/3 (100%) | 3/3 (100%) | 2/3 (67%) | **8/9 (89%)** |
| Concluiu sem erro | 2/3 (67%) | 3/3 (100%) | 1/3 (33%) | **6/9 (67%)** |
| Abandono | 0 | 0 | 1 (E7) | **1/9 (11%)** |
| Tempo médio (quem concluiu) | 4 min 55 s | 4 min 45 s | 9 min 43 s | **6 min 03 s** |
| Atritos registrados (⚠ + ✖) | 7 | 6 | 14 | **27** |
| Etapa com mais atrito | E7 Registrar estudo (3/3) | E9 Painel (2/3) | E3 Entrar (3/3), depois E2 e E7 | **E7 Registrar estudo (6/9)** |
| Facilidade (1–5) | 3,67 | 4,00 | 2,00 | **3,22** |
| Clareza (1–5) | 4,00 | 3,67 | 2,33 | **3,33** |
| Confiança (1–5) | 4,00 | 3,67 | 2,00 | **3,22** |
| Intenção de uso (1–5) | 3,33 | 3,67 | 3,00 | **3,33** |
| SUS médio | 75,0 | 75,0 | 41,7 | **63,9** |
| Entendeu o "Revisar" | 3/3 | 3/3 | 1/3 | **7/9** |
| Percepção de valor | Gostam do % por matéria; valor fica menor para quem estuda lendo. | Valor alto (substituiria planilha e bloco de notas) se houver edição e foco por assunto. | Gostam da ideia ("ver a nota de cada matéria"), mas não se sentem capazes de usar sozinhos. | Proposta aprovada; execução trava no registro. |
| Principal objeção | Atrito para começar e registrar no celular. | Perda de dados e falta de edição. | Medo de errar e não conseguir corrigir. | — |

### 5.2 Principais achados e padrões

#### Padrões que se repetiram entre os grupos

1. **O campo "Tempo (minutos)" foi o maior ponto de atrito, nos 3 grupos (4 de 9 pessoas).** P2 precisou parar para converter, P3 digitou "1,5" e foi barrado, P7 digitou "1:30", que virou 130 e foi salvo errado, e P9 abandonou o fluxo nessa conta. A dica "1 hora = 60 minutos" ajuda quem lê (P2, P8), mas não resolve o problema: as pessoas falam do tempo em horas.
2. **A data que já vem com "hoje" causou erro silencioso em 2 grupos (P1 e P7).** O aviso de sucesso ("Estudo registrado: Frações (6 de 10 certos).") não mostra a data, então ninguém percebe o erro. Quem acertou a data (P2, P3, P4, P5, P6, P8) só acertou porque a tarefa dizia "ontem" com ênfase.
3. **Ter que entrar de novo depois de criar a conta incomodou nos 3 grupos (P3, P5, P8) e causou um erro grave no G3 (P7 entrou na conta demo).** O passo extra soa como falha ("Será que não deu certo?").
4. **Não dá para corrigir um estudo (G2 e G3: P6 e P7).** O único botão é **Excluir**. Quem tem medo de apagar (P7, P8) prefere deixar o dado errado.
5. **O painel diz a situação, mas não explica a regra.** P1 confundiu "acerto geral", P6 não achou a regra das cores e P8 achou que "Revisar" era conferir os dados. A legenda ("Revisar: acerto abaixo de 70%…") só existe na página Matérias.

#### Achados específicos de um grupo

| Grupo | Achado | Evidência |
|-------|--------|-----------|
| G1 | **Estudo sem exercícios fica com o selo "Sem registros"**, mesmo com tempo registrado. | P2 registrou 60 min de leitura em Anatomia e recebeu "Sem registros" e acerto "—". |
| G1 | **No celular, o "Sair" fica escondido no menu "☰"**. | P2 levou 20 s para achar. |
| G1 | **A senha apagada depois de um erro** irrita quem tem pressa. | P3: "Apagou minhas senhas?". |
| G2 | **O botão "Limpar" ao lado de "Registrar estudo" apaga tudo** sem perguntar. | P5 perdeu o formulário e refez tudo (+1 min 20 s). |
| G2 | **Falta foco por assunto** ("revisar o quê?"). | P4 quer ver "Frações 60%"; P6 quer a regra das cores. |
| G2 | **O menu "Registrar estudo" aparece antes de existir matéria.** | P5 deu 2 cliques a mais. |
| G2 | **A prova não tem horário.** | P4 procurou onde pôr "19h". |
| G3 | **A frase da conta demo na tela Entrar** é lida como instrução. | P7 entrou na conta demo e viu dados de outra pessoa. |
| G3 | **Sem "mostrar senha"**, a confirmação falha várias vezes. | P7 errou 1 vez, P9 errou 2 vezes (2 min 50 s na tela). |
| G3 | **"Revisar" é ambíguo** para quem não é estudante habitual. | P8 entendeu como conferir os dados; P9 não soube dizer. |
| G3 | **A caixa vermelha "Excluir matéria" sempre visível** dá medo. | P8: "Melhor nem chegar perto." |
| G3 | **No celular, o formulário de registro é longo e o teclado cobre os campos.** | P9 rolou várias vezes antes de abandonar. |
| G3 | **"Exercícios feitos" × "Exercícios certos"** não é óbvio. | P9: "Certos é os que eu acertei ou os que o professor passou?". |

#### O que funcionou bem (nos 3 grupos)

- **O painel vazio com "Vamos começar?" e os 3 passos** levou 8 das 9 pessoas direto para cadastrar a matéria (a exceção foi P5, que escolheu o menu).
- **Abrir o Registrar estudo com a matéria já escolhida** (vindo do detalhe) evitou erro de seleção: ninguém escolheu a matéria errada.
- **O selo em palavras e cor ("Revisar" em vermelho)** foi entendido por 7 de 9.
- **No notebook, o botão "Sair" no menu** foi achado de primeira por todos.

### 5.3 Lista priorizada de melhorias no fluxo

Prioridade = gravidade (escala de Nielsen, 0–4) × quantos grupos foram afetados.

| # | Problema encontrado | Evidência nos grupos | Gravidade | Solução proposta | Onde mexer |
|---|---------------------|----------------------|-----------|------------------|------------|
| **1** | O tempo é pedido em **minutos**; as pessoas pensam em horas. Causou erro silencioso (130 min) e um abandono. | G1: P2, P3 · G3: P7, P9 (abandono) — **4/9, 2 grupos** | **4** | Trocar por **dois campos: Horas e Minutos** (0–10 h, 0–59 min), juntados no servidor em `minutos`. Mostrar ao vivo: "= 1 h 30 min". | `registrar.html`, `registrar_enviar` (`main.py`), `script.js` |
| **2** | A **data já vem como hoje** e o erro passa despercebido. | G1: P1 · G3: P7 — **2/9, 2 grupos** | **3** | Botões rápidos **Hoje / Ontem** acima do campo de data, com a data escrita por extenso ("ontem, 26/11"). Mostrar a data no aviso de sucesso: "Estudo de 26/11/2026 registrado…". | `registrar.html`, `registrar_enviar` |
| **3** | **Não dá para editar** um estudo; o medo de excluir faz o erro ficar. | G2: P6 · G3: P7 — **2/9, 2 grupos** | **3** | Implementar o requisito **EST-07** (Editar estudo): botão **Editar** em cada linha do histórico, reaproveitando o formulário de registro. | `materia.html`, novas rotas `/estudo/<id>/editar` |
| **4** | **Login de novo depois do cadastro**, e a frase da **conta demo** na tela Entrar é lida como instrução. | G1: P3 · G2: P5 · G3: P7 (entrou na demo), P8 — **4/9, 3 grupos** | **3** | **Entrar automaticamente** depois de criar a conta (gravar `session['usuario']` no `cadastro_enviar` e ir direto ao Painel). Tirar a frase da demo da tela Entrar e pôr na página Início como um botão separado, "Ver um exemplo pronto". | `cadastro_enviar`, `entrar.html`, `home.html` |
| **5** | **Senha:** sem "mostrar senha", confirmação falha, e os campos são apagados depois de um erro. | G1: P3 · G3: P7, P9 — **3/9, 2 grupos** | **3** | Botão **"Mostrar senha"** (ícone de olho com `aria-label`). Avisar ao vivo que as senhas estão diferentes, embaixo do campo Confirmar. Mostrar o erro junto do campo (`is-invalid` + `aria-describedby`). | `cadastro.html`, `entrar.html`, `script.js` |
| **6** | O botão **Limpar** apaga o formulário inteiro sem perguntar. | G2: P5 — **1/9** (perda total do que digitou) | **3** | **Remover o botão Limpar** do Registrar estudo e pôr um link **Cancelar** que volta para a matéria sem apagar nada. | `registrar.html` |
| **7** | **Estudo sem exercícios fica "Sem registros"**, mesmo com tempo salvo. | G1: P2 — **1/9**, mas afeta todas as matérias de leitura | **3** | Nova situação **"Sem exercícios"** quando há tempo e 0 exercícios. Mudar o "Sem registros" só para quando não há nenhum estudo. Painel: "Estude com exercícios para medir o acerto". | `_partials/situacao.html`, `painel.html` |
| **8** | **"Revisar" é ambíguo** e a regra das cores não aparece no painel. "Acerto geral" confunde. | G1: P1 · G2: P6 · G3: P8, P9 — **4/9, 3 grupos** | **2** | Trocar o rótulo para **"Estudar de novo"** (ou manter "Revisar" com a frase "Estude de novo esta matéria"). Colocar a legenda (< 70% / 70–79% / ≥ 80%) embaixo da tabela do painel. Renomear para **"Acerto em todas as matérias"**. | `situacao.html`, `painel.html` |
| **9** | O painel diz **qual matéria** revisar, mas não **qual assunto**. | G2: P4, P6 — **2/9** | **2** | Na tabela "O que revisar", mostrar o assunto com pior acerto ("Frações · 6 de 10"). | `buscar_materias` / `painel.html` |
| **10** | **Formulário longo no celular**; dúvida entre "feitos" e "certos". | G1: P3 · G3: P9 — **2/9** | **2** | Agrupar em 2 blocos ("O que estudou" e "Exercícios") e mover **Observações** para um "Adicionar observação" recolhido. Trocar os rótulos para **"Quantos exercícios você fez?"** e **"Quantos você acertou?"**. | `registrar.html` |
| **11** | A caixa **Excluir matéria** sempre visível assusta. | G3: P8 — **1/9** | **1** | Mover para dentro de **Editar** (zona de perigo no fim da tela de edição). | `materia.html`, `materia_form.html` |
| **12** | **Sair escondido** no menu do celular. | G1: P2 — **1/9** | **1** | Manter o "Sair" no menu e acrescentar o atalho para o Perfil (com Sair) ao lado do botão "☰" no celular. | `navbar.html` |
| **13** | Menu **Registrar estudo** aparece antes de existir matéria. | G2: P5 — **1/9** | **1** | Manter a tela explicativa, que funcionou, e esconder o item do menu enquanto o aluno não tiver matéria. | `navbar.html` |
| **14** | Prova **sem horário**. | G2: P4 — **1/9** | **1** | Campo opcional "Horário da prova" (fora do escopo desta versão; anotar no PRD). | `docs/prd/` |

**Pacote recomendado para a próxima versão (atinge 7 das 9 pessoas, incluindo o abandono e os 2 erros salvos):** melhorias **1, 2, 4, 5, 6 e 7**. São mudanças pequenas em templates e no `main.py`, sem mudar o esquema do banco. A **3** (editar estudo) muda as rotas e pode vir logo depois.

---

## 6. Conclusão da Documentação

### 6.1 Síntese executiva

O fluxo "Primeiro uso — do cadastro ao que revisar" foi testado com 9 usuários sintéticos de 3 grupos. **8 de 9 chegaram ao fim (89%)**, mas só **6 de 9 terminaram com os dados certos (67%)**. A meta do PRD era ≥ 80% de sucesso. O SUS médio ficou em **63,9**, abaixo da média de mercado (68), e a meta do PRD era ≥ 68.

O resultado muda muito por grupo. Os grupos de estudantes (G1 e G2) usaram o sistema bem: SUS 75, facilidade 3,67–4,00 e nenhum abandono. Os incômodos deles foram de **eficiência** (login repetido, Limpar, falta de edição). O grupo 45+ (G3) teve **SUS 41,7, uma desistência e um erro salvo sem perceber**. O problema dele é de **segurança para errar**: tempo em minutos, senha escondida, conta demo na tela Entrar e nenhuma forma de corrigir.

A proposta de valor foi bem recebida nos 3 grupos ("ver a nota de cada matéria"; intenção de uso média de 3,33/5). O ponto que derruba a experiência é **um só: a tela Registrar estudo (E7)**. Ela concentrou o abandono, os 2 erros salvos e o retrabalho.

### 6.2 Status de validação do fluxo

| Hipótese | Status | Justificativa |
|----------|--------|---------------|
| H-A Criar conta e entrar é óbvio | **Parcialmente validada** | Todos criaram a conta, mas 4/9 estranharam ter que entrar de novo e 1 entrou na conta demo. |
| H-B Entende que precisa de matéria antes | **Validada** | 8/9 seguiram o guia do painel; P5 se recuperou sozinho. |
| H-C Campos do Registrar estudo são claros | **Não validada** | Tempo em minutos (4/9 com atrito, 1 abandono) e data já preenchida (2 erros salvos). |
| H-D Entende o resultado | **Parcialmente validada** | 7/9 entenderam "Revisar"; ninguém do G1/G2 errou, mas 2/3 do G3 não entenderam. |
| H-E Encontra como sair | **Validada** | 8/8 que chegaram saíram; 1 atraso no celular. |
| H-F Vê valor e usaria | **Parcialmente validada** | Intenção de uso 3,33/5; G2 diz que trocaria a planilha se houver edição. |

**Status geral do fluxo: VALIDADO COM RESSALVAS para o público principal (G1 e G2); NÃO VALIDADO para o público secundário 45+ (G3).**

### 6.3 Próximos passos

1. **Implementar o pacote prioritário** (melhorias 1, 2, 4, 5, 6 e 7 da seção 5.3) e registrar os commits na tabela 7.9 de `07-relatorio-de-resultados.md`.
2. **Atualizar o PRD:** EST-07 (editar estudo) passa de prioridade Baixa para **Alta**. Acrescentar os requisitos "entrar automaticamente após o cadastro", "tempo em horas e minutos" e "situação Sem exercícios".
3. **Refazer o teste com pessoas reais**, com no mínimo 1 pessoa de cada grupo, usando o kit presencial (`02` a `07`) e a mesma tarefa da seção 2.3. Metas de reteste: conclusão sem erro ≥ 80%, nenhum abandono, SUS ≥ 68 e facilidade do G3 ≥ 3.
4. **Comparar antes × depois:** repetir a tabela 5.1 com os novos números.
5. **Rodar o Lighthouse (Acessibilidade)** nas telas E2, E7 e E9 depois das mudanças, para garantir que os novos botões (mostrar senha, Hoje/Ontem, Horas/Minutos) seguem a WCAG 2.1 AA.

### 6.4 Limitações

- Os participantes são **personas sintéticas**. Os comportamentos foram derivados do perfil e das regras reais da interface, mas não substituem a observação de pessoas reais. Reações emocionais, tempos e notas são estimativas para priorizar o trabalho.
- São 3 pessoas por grupo e uma única sessão por pessoa: a pesquisa não mede o uso ao longo do semestre.
- A tarefa dizia "ontem" e "uma hora e meia" de propósito, para estressar a data e o tempo. Em uso real, a frequência desses erros pode ser outra.

---

## Anexo — Status das melhorias após a pesquisa

Depois desta pesquisa, a versão 3 do StudyPlan implementou **12 das 14 melhorias** da seção 5.3 (todas as de gravidade 3 e 4). O detalhamento do antes e depois de cada tela está em `docs/analise-funcionalidades.md`.

| # | Melhoria | Status |
|---|----------|--------|
| 1 | Tempo em horas + minutos com total por extenso | Feita |
| 2 | Botões Hoje / Ontem e data no aviso de sucesso | Feita |
| 3 | Editar estudo (EST-07) | Feita |
| 4 | Entrar direto após criar a conta; demo como botão no Início | Feita |
| 5 | Mostrar senha, aviso ao vivo e campo com erro destacado | Feita |
| 6 | Botão Limpar removido (Cancelar no lugar) | Feita |
| 7 | Situação "Sem exercícios" | Feita |
| 8 | Legenda das situações no painel; "Acerto em todas as matérias" | Feita (rótulo "Revisar" mantido, explicado na legenda) |
| 9 | Pior assunto no painel e no detalhe | Feita |
| 10 | Formulário em blocos e perguntas "Quantos você fez/acertou?" | Feita |
| 11 | Excluir matéria movido para a tela de edição | Feita |
| 12 | Atalho para Sair no celular | Pendente (avaliar no reteste) |
| 13 | "Registrar estudo" escondido no menu sem matéria | Feita |
| 14 | Horário da prova | Pendente (anotado no PRD) |
