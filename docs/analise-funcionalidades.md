# Análise geral das funcionalidades e refinamento (versão 3)

**Data:** 27/11/2026 · **Autor:** João Ebrahim
**Base da análise:** revisão de todas as telas e rotas do sistema, avaliação heurística (`docs/ihc/08-avaliacao-heuristica.md`) e pesquisa do fluxo com 3 grupos (`docs/ihc/09-pesquisa-teste-de-fluxo.md`).

Este documento registra, funcionalidade por funcionalidade, **como estava**, **o problema encontrado**, **o que mudou** e **o que ainda fica para depois**. Também resume o refinamento de design e de textos (copy).

---

## 1. Resumo do que mudou

| Área | Principais mudanças |
|------|---------------------|
| **Catálogo de matérias (novo)** | O aluno escolhe entre **153 matérias** em 9 áreas (Exatas e Tecnologia, Engenharias, Saúde, Negócios e Gestão, Direito, Humanas e Educação, Ensino Médio e ENEM, Concursos, Idiomas) ou digita **qualquer outro nome**. Tem busca com sugestões enquanto digita e escolha por área. Matéria repetida é bloqueada. |
| **Conta** | Entra automaticamente depois de criar a conta; botão "Mostrar" senha; aviso na hora se as senhas estão diferentes; campo com erro destacado; botão "Ver um exemplo pronto" no Início (a frase da conta demo saiu da tela Entrar). |
| **Registrar estudo** | Tempo em **horas + minutos** com total por extenso; botões **Hoje / Ontem**; data futura bloqueada; perguntas mais claras ("Quantos você fez?", "Quantos você acertou?"); botão **Limpar** removido; aviso de sucesso mostra a data. |
| **Editar estudo (novo)** | Cada estudo do histórico tem **Editar** (requisito EST-07). |
| **Situação** | Duas situações novas: **Sem exercícios** (estudou, mas sem exercícios) e **Sem estudos** (no lugar de "Sem registros"). Selos com ícone. |
| **Painel** | "O que revisar" ordenado por urgência, com **pior assunto**, **dias até a prova** e **legenda** das situações; cartões com "faltam X dias" e "X de Y matérias em dia". |
| **Detalhe da matéria** | Dica "Por onde começar" com o pior assunto; **Excluir matéria** saiu do detalhe e foi para a tela de edição. |
| **Menu** | "Registrar estudo" só aparece quando o aluno já tem matéria. |
| **Design** | Cartões de número com faixa azul, rótulos em caixa alta, barras de acerto coloridas, selos com ícone, zona de perigo, botões de sugestão com 44 px de altura. Mantida a identidade: cantos retos, Arial, bordas. |
| **Copy** | Textos reescritos em todas as telas, mais diretos e orientados à próxima ação (detalhes na seção 4). |

---

## 2. Análise por funcionalidade

Legenda: ✅ resolvido nesta versão · 🔜 fica para depois.

### 2.1 Início e Sobre (páginas públicas)

| Antes | Problema | Mudança | Status |
|-------|----------|---------|--------|
| Título "StudyPlan: organize os seus estudos". | Diz o que o site é, não o que o aluno ganha. | Título "Saiba o que revisar antes da prova" e texto focado no resultado. | ✅ |
| Só botão "Criar conta". | Quem quer só conhecer não tinha caminho, e a conta demo ficava escondida na tela Entrar. | Botão **Ver um exemplo pronto**, que entra na conta demo com um clique e mostra um aviso amarelo explicando. | ✅ |
| "Como funciona" genérico. | Não mencionava o catálogo nem o "pior assunto". | Passos reescritos com o que o sistema realmente faz. | ✅ |
| — | Não dizia para quem é o site. | Seção **Para quem é** (universitários, quem trabalha e estuda, concursos e ENEM), alinhada aos 3 grupos da pesquisa. | ✅ |
| Sobre sem citar acessibilidade concreta nem a pesquisa. | — | Cita WCAG 2.1 AA e a pesquisa de usabilidade em `docs/ihc`. | ✅ |

### 2.2 Criar conta

| Antes | Problema (evidência) | Mudança | Status |
|-------|----------------------|---------|--------|
| Depois de criar, ia para Entrar e pedia a senha de novo. | 4/9 participantes estranharam; 1 entrou na conta demo por engano (pesquisa, melhoria #4). | Cria a sessão na hora e vai direto ao Painel: "Conta criada! Bem-vindo(a)…". | ✅ |
| Senha sempre escondida. | Confirmação falhou várias vezes no G3 (P7, P9). | Botão **Mostrar / Esconder** (com `aria-pressed`) nos campos de senha. | ✅ |
| Erro "senhas diferentes" só depois de enviar. | Mesma evidência. | Aviso ao vivo embaixo de "Repita a senha" ("As senhas são iguais" / "ainda estão diferentes"), com `aria-live`. | ✅ |
| Erro só no topo do formulário. | Em tela pequena passava despercebido (heurística A5). | O campo com erro fica com **borda vermelha**, `aria-invalid`, ligado ao erro por `aria-describedby` e recebe o foco. | ✅ |
| As senhas são apagadas depois de um erro. | Irritou P3 e P7. | Mantido de propósito: por segurança, a senha nunca volta do servidor para a página. O aviso ao vivo reduz o erro antes de enviar. | ✅ (decisão) |
| — | Não existe "esqueci minha senha". | Precisa de envio de e-mail; fora do escopo (PRD seção 7). | 🔜 |

### 2.3 Entrar e Sair

| Antes | Problema | Mudança | Status |
|-------|----------|---------|--------|
| Frase "Use a conta de demonstração: demo@… / demo123" embaixo do cartão. | Lida como instrução (P7 entrou na demo). | Frase removida; a demo agora é o botão "Ver um exemplo pronto" no Início. | ✅ |
| Erro "E-mail ou senha incorretos." | Não dizia o que fazer. | "E-mail ou senha incorretos. Confira e tente de novo." e os campos destacados. | ✅ |
| Senha sem "mostrar". | — | Botão **Mostrar**. | ✅ |
| "Sair" dentro do menu ☰ no celular. | P2 levou 20 s para achar. | Mantido no menu (padrão da web); o Perfil também tem o botão Sair. | 🔜 avaliar no reteste |

### 2.4 Matérias — o catálogo (pedido principal)

| Antes | Problema | Mudança | Status |
|-------|----------|---------|--------|
| Campo de texto livre "Nome da matéria". | O aluno precisava digitar tudo e podia escrever errado ou cadastrar a mesma matéria duas vezes. | **Catálogo com 153 matérias** (`catalogo.py`) em 9 áreas. O campo tem **sugestões enquanto digita** (`<datalist>`). | ✅ |
| — | Nem toda matéria existe em uma lista. | O texto deixa claro: "Não achou? Escreva o nome do jeito que quiser." Qualquer nome é aceito. | ✅ |
| — | Escolher por área é mais fácil para quem não sabe o nome exato. | Seção **Ou escolha por área**, com uma área aberta por vez (`<details>`). Cada matéria é um link que preenche o campo; funciona mesmo sem JavaScript. | ✅ |
| — | Matéria repetida. | Bloqueada sem diferenciar maiúsculas nem espaços: "Você já tem a matéria “Matemática” no seu plano." No catálogo, as que já estão no plano aparecem marcadas com ✓. | ✅ |
| "Excluir matéria" no fim do detalhe, sempre visível. | Dava medo (P8). | Movido para uma **zona de perigo** na tela **Editar matéria**. | ✅ |
| Campos opcionais sem indicação. | — | "(opcional)" escrito ao lado de Professor(a) e Data da prova. | ✅ |
| Prova sem horário. | P4 procurou. | Fica anotado no PRD como evolução. | 🔜 |

### 2.5 Registrar e editar estudo

| Antes | Problema (evidência) | Mudança | Status |
|-------|----------------------|---------|--------|
| "Tempo (minutos)". | Maior atrito da pesquisa: 4/9 com dificuldade, 1 abandono, 1 erro salvo (130 min) — melhoria #1. | Dois campos, **Horas** e **Minutos**, com o total escrito por extenso ("Total: 1 hora e 30 minutos.") ao vivo. O servidor junta tudo em minutos. | ✅ |
| Data já preenchida com hoje, sem destaque. | 2 erros silenciosos (P1, P7) — melhoria #2. | Botões **Hoje / Ontem**, dica "Confira a data", e o aviso de sucesso mostra a data: "Estudo de 26/11/2026 registrado: Frações, 1 h 30 min, 6 de 10 certos." | ✅ |
| Data no futuro era aceita. | Erro de digitação possível. | Bloqueada no navegador (`max`) e no servidor. | ✅ |
| Botão **Limpar** ao lado de Registrar. | P5 apagou tudo sem querer — melhoria #6. | Removido. No lugar, **Cancelar** volta para a matéria sem apagar nada. | ✅ |
| "Exercícios feitos" / "Exercícios certos". | P9: "Certos é os que eu acertei ou os que o professor passou?" | "Quantos você fez?" / "Quantos você acertou?", agrupados em "Exercícios (se não fez, deixe 0)", já começando em 0. | ✅ |
| Formulário longo, sem divisão. | Cansativo no celular. | Dividido em 2 blocos com `fieldset`/`legend`: "O que você estudou" e "Exercícios". | ✅ |
| Não dava para editar um estudo. | P6 e P7 — melhoria #3 / EST-07. | Botão **Editar** em cada linha do histórico, reaproveitando o mesmo formulário. | ✅ |
| Mensagem de erro de acertos genérica. | — | "Você acertou 11, mas fez só 10 exercícios. O número de acertos não pode ser maior." | ✅ |

### 2.6 Situação das matérias

| Antes | Problema | Mudança | Status |
|-------|----------|---------|--------|
| Estudo sem exercícios deixava a matéria como "Sem registros". | P2 registrou 1 h de leitura e viu "Sem registros" — melhoria #7. | Nova situação **Sem exercícios** ("você estudou, mas ainda não dá para medir o acerto"). "Sem registros" virou **Sem estudos** e só aparece quando não há nenhum estudo. | ✅ |
| Regra das cores só na página Matérias. | P1, P6, P8, P9 não entenderam a regra — melhoria #8. | Legenda **"O que significa cada situação?"** no Painel e em Matérias, explicando com a ação esperada ("Estude essa matéria de novo, começando pelo pior assunto."). | ✅ |
| Selo só com texto e cor. | — | Selo com **ícone + palavra + cor** (a cor nunca é a única informação). | ✅ |

### 2.7 Painel

| Antes | Problema | Mudança | Status |
|-------|----------|---------|--------|
| "O que revisar" na ordem das provas. | Não mostrava o que é mais urgente. | Ordem: Revisar → Atenção → Sem exercícios → Sem estudos; empate decidido pela prova mais próxima. | ✅ |
| Mostrava a matéria, não o assunto. | P4: "revisar o quê?" — melhoria #9. | Coluna **Pior assunto** ("Variância · 8 de 14"). | ✅ |
| "Acerto geral". | P1 e P8 confundiram. | "Acerto em todas as matérias" + "2 de 5 matéria(s) em dia". | ✅ |
| Próxima prova só com a data. | — | "faltam 10 dias" / "é amanhã" / "é hoje". | ✅ |
| Painel vazio: "Vamos começar?". | Funcionou bem na pesquisa (8/9). | Mantido, com texto mais direto: "Comece em 3 passos". | ✅ |

### 2.8 Menu, perfil e erros

| Antes | Problema | Mudança | Status |
|-------|----------|---------|--------|
| "Registrar estudo" no menu mesmo sem matéria. | P5 caiu na tela de aviso. | Item só aparece quando o aluno tem pelo menos 1 matéria. | ✅ |
| Botão do perfil só com o nome. | Leitor de tela não sabia para onde ia. | Texto escondido "(meu perfil)" para leitor de tela. | ✅ |
| Rodapé sem links. | — | Links para Sobre e para o código no GitHub. | ✅ |
| — | Editar dados da conta e excluir a conta. | Fora do escopo desta versão. | 🔜 |

### 2.9 Segurança (revisada, sem regressões)

Tudo o que já existia continua: senha com hash, sessão em cookie `HttpOnly` + `SameSite=Lax`, token CSRF em **todos** os formulários novos (incluindo "Ver um exemplo pronto" e "Editar estudo"), autorização por dono (editar estudo de outro aluno dá 404) e SQL com parâmetros. O texto dos botões de excluir continua indo por `data-confirmar` (nunca dentro de JavaScript), então um assunto com aspas não injeta código.

---

## 3. Refinamento de design

A identidade visual escolhida antes (cantos retos, fonte Arial, caixas com borda, azul `#0a58ca`) foi **mantida**. O refinamento foi de hierarquia e clareza:

| Elemento | Antes | Depois |
|----------|-------|--------|
| Cartões de número | Caixa simples com texto pequeno em cima. | Faixa azul de 4 px à esquerda, rótulo em caixa alta, número de 28 px e uma linha de contexto ("faltam 10 dias"). |
| Acerto nas tabelas | Só o número. | Número + **barra colorida** (vermelha, amarela ou verde), marcada como decorativa (`aria-hidden`). |
| Selos | Texto colorido. | Ícone + texto + cor, com tamanho levemente maior. |
| Catálogo | — | Botões de sugestão com borda, 44 px de altura (área de toque), que ficam azuis ao passar o mouse; as matérias que já estão no plano aparecem em cinza com ✓. |
| Formulários | Uma coluna corrida. | Blocos com título (`legend`), "(opcional)" em cinza, campo com erro com borda vermelha de 2 px. |
| Ações perigosas | Caixa "Excluir" no meio do detalhe. | **Zona de perigo** com borda vermelha clara, só na tela de edição. |
| Avisos (flash) | Ícone e texto. | Ícone preenchido alinhado ao texto, com mais respiro. |
| Movimento | — | `prefers-reduced-motion` desliga as animações para quem prefere. |

O contraste continua dentro da WCAG 2.1 AA: azul no branco 6,4:1, azul no fundo cinza 5,8:1, e os textos dos selos usam as cores "emphasis" do Bootstrap sobre fundo "subtle".

---

## 4. Refinamento de textos (copy)

Princípios usados: **frases curtas**, **falar com o aluno (você)**, **dizer a próxima ação** e **erro que explica como corrigir**.

| Onde | Antes | Depois |
|------|-------|--------|
| Título do Início | StudyPlan: organize os seus estudos | Saiba o que revisar antes da prova |
| Botão principal | Criar conta grátis | Criar minha conta grátis |
| Criar conta (título) | Criar conta | Crie a sua conta |
| Botão do cadastro | Criar conta | Criar conta e começar |
| Senha | Senha / Confirmar senha | Crie uma senha / Repita a senha |
| Conta criada | Conta criada! Agora é só entrar com o seu e-mail e senha. | Conta criada! Bem-vindo(a), Ana. Comece cadastrando a sua primeira matéria. |
| Login | Bem-vindo(a), Ana! | Que bom te ver, Ana! |
| Erro de login | E-mail ou senha incorretos. | E-mail ou senha incorretos. Confira e tente de novo. |
| E-mail inválido | Digite um e-mail válido, como nome@email.com. | Esse e-mail parece incompleto. Use o formato nome@email.com. |
| Nova matéria (título) | Nova matéria | Adicionar matéria ao plano |
| Botão | Cadastrar matéria | Adicionar ao meu plano |
| Matéria criada | Matéria “X” cadastrada. | “X” entrou no seu plano. Agora registre o seu primeiro estudo dela. |
| Campo tempo | Tempo (minutos) | Por quanto tempo? · Horas · Minutos |
| Campo data | Data | Quando você estudou? |
| Exercícios | Exercícios feitos / Exercícios certos | Quantos você fez? / Quantos você acertou? |
| Estudo salvo | Estudo registrado: Frações (6 de 10 certos). | Estudo de 26/11/2026 registrado: Frações, 1 h 30 min, 6 de 10 certos. |
| Cartão do painel | Acerto geral | Acerto em todas as matérias |
| Selo | Sem registros | Sem estudos / Sem exercícios |
| Tudo em dia | Nenhuma matéria precisa de revisão agora. | Todas as matérias estão com 80% de acerto ou mais. Continue assim. |
| Página protegida | Entre na sua conta para continuar. | Entre na sua conta para ver essa página. |
| Sair | Você saiu da sua conta. | Você saiu da sua conta. Até a próxima! |

---

## 5. Status das melhorias da pesquisa (doc 09, seção 5.3)

| # | Melhoria | Status |
|---|----------|--------|
| 1 | Tempo em horas + minutos | ✅ |
| 2 | Atalhos Hoje / Ontem e data no aviso | ✅ |
| 3 | Editar estudo (EST-07) | ✅ |
| 4 | Entrar direto após o cadastro e tirar a demo da tela Entrar | ✅ |
| 5 | Mostrar senha, aviso ao vivo e erro no campo | ✅ |
| 6 | Remover o botão Limpar | ✅ |
| 7 | Situação "Sem exercícios" | ✅ |
| 8 | Legenda no painel e "Acerto em todas as matérias" | ✅ (o rótulo "Revisar" foi mantido, curto, e a legenda explica: "Estude essa matéria de novo") |
| 9 | Pior assunto no painel | ✅ |
| 10 | Formulário em blocos e rótulos em forma de pergunta | ✅ |
| 11 | Excluir matéria na tela de edição | ✅ |
| 12 | Atalho para Sair no celular | 🔜 avaliar no reteste |
| 13 | Esconder "Registrar estudo" sem matéria | ✅ |
| 14 | Horário da prova | 🔜 |

**12 de 14 melhorias implementadas.** O próximo passo é repetir o teste com pessoas reais (kit `docs/ihc/02` a `07`) e comparar com os números da pesquisa.

---

## 6. Como foi verificado

- **Teste automático com o cliente de testes do Flask (40 verificações)**, cobrindo: cadastro que já entra, senha destacada, catálogo e pré-preenchimento, matéria repetida, matéria fora do catálogo, menu condicional, horas/minutos, data futura, acertos maior que feitos, aviso com data, situação Sem exercícios, ordem do painel, pior assunto, editar estudo, autorização (404 para dados de outro aluno), excluir na tela de edição, botão demo e login errado.
- **Teste no navegador (Chromium)**: mostrar senha, aviso ao vivo das senhas, clique numa sugestão do catálogo, botões Hoje/Ontem, total do tempo por extenso e estado "Salvando...", sem erros de JavaScript no console.
- **Conferência visual** no notebook (1280 px) e no celular (390 px).

---

## 7. Versão 4 — Painel × Matérias sem redundância e novo design (AV3)

### 7.1 O problema: as duas telas mostravam a mesma coisa

Na versão 3, o **Painel** tinha uma tabela "O que revisar" (matéria, situação, acerto, pior assunto, prova) e a página **Minhas matérias** tinha outra tabela quase igual (matéria, situação, acerto, tempo, prova). As duas tinham também a mesma legenda. O aluno via a mesma informação duas vezes e não ficava claro **para que serve cada tela**.

Na IHC isso fere três heurísticas de Nielsen:

| Heurística | Por quê |
|------------|---------|
| **H8 — Design estético e minimalista** | Informação repetida compete com a informação nova e aumenta a carga de leitura. |
| **H4 — Consistência** | A mesma tabela em dois lugares, com colunas um pouco diferentes, gera a dúvida "qual das duas está certa?". |
| **H6 — Reconhecer em vez de lembrar** | Sem um objetivo claro por tela, o aluno precisa lembrar onde está cada coisa. |

### 7.2 A solução: uma pergunta por tela

| Tela | Pergunta que responde | O que mostra (e só isso) |
|------|----------------------|--------------------------|
| **Painel** | "O que eu faço agora?" | Próxima prova (contagem regressiva + botão "Estudar para essa prova"), últimos 7 dias, acerto geral, **Foco de agora** (no máximo 3 matérias, com o pior assunto e o botão Registrar estudo), **Seu plano** (quantas matérias em cada situação, com link para Matérias filtrada) e **Últimos estudos**. |
| **Minhas matérias** | "Como está cada matéria do meu plano?" | **Todas** as matérias em cartões, **filtros por situação** com contadores (Todas 5 · Revisar 1 · Atenção 1…), a legenda das situações e o botão Adicionar matéria. |
| **Detalhe da matéria** | "O que eu já estudei nessa matéria?" | Resumo da matéria, dica "Por onde começar" e o histórico de estudos (editar/excluir). |

O fluxo entre elas ficou em funil: o **Painel** aponta o foco → **Seu plano** leva para **Matérias** já filtrada (ex.: só "Revisar") → o cartão leva ao **Detalhe** → **Registrar estudo** → volta ao Detalhe atualizado. Cada passo aprofunda, nenhum repete.

**Verificação:** o teste automático confere que o Painel não tem mais tabela nem legenda, e que o filtro de Matérias funciona (e ignora valores inválidos na URL).

### 7.3 Novo design (inspirado em apresentações de identidade de marca)

| Elemento | Decisão | Motivo (IHC/WCAG) |
|----------|---------|-------------------|
| **Tipografia** | Títulos em **Space Grotesk** (grande, espaçamento apertado) e texto em **Inter**, carregadas do Google Fonts. | Hierarquia visual forte: o olho acha primeiro o título e o número importante (H8). Inter é muito legível em telas pequenas. |
| **Cores** | Paleta de uma família só: índigo-escuro `#1E1B4B` (blocos escuros e texto), índigo `#4F46E5` (ações), lavanda `#A5B4FC`/`#C7D2FE` (destaques) e fundo `#F5F6FB`. Ver 7.5. | Contrastes conferidos: índigo no branco 6,3:1, branco no índigo 6,3:1, branco no índigo-escuro 16:1, lavanda no índigo-escuro 8:1, texto secundário 5,9:1, borda de campo 3,7:1 (mínimo 3:1 para componentes, WCAG 1.4.11). |
| **Cartões "bento"** | Cartões arredondados (20 px) em grade, cada um com uma informação. | Agrupa o que é relacionado (proximidade, Gestalt) e cria pontos de leitura claros. |
| **Cartão de destaque** | A próxima prova fica num cartão índigo com o número de dias gigante em branco. | É a informação mais urgente; o destaque de cor e tamanho mostra a prioridade sem precisar ler tudo (H1). |
| **Seções numeradas** | "01 Foco de agora · 02 Seu plano · 03 Últimos estudos". | Mostram a ordem de leitura e de prioridade. |
| **Etiquetas em pílula e filtros** | Selos de situação, filtros e sugestões do catálogo em formato de pílula com 44 px de altura. | Área de toque confortável (WCAG 2.5.5) e aparência de "botão" deixa claro que dá para clicar. |
| **Bolinhas dos 7 dias** | Quadradinhos lavanda nos dias em que o aluno estudou. | Feedback visual imediato de constância. É decorativo (`aria-hidden`); o mesmo dado está em texto ("3 estudo(s) em 3 de 7 dias"). |
| **Cartão inteiro clicável** | Em Matérias o cartão todo leva ao detalhe (o link real fica no título). | Alvo grande (lei de Fitts) e leitor de tela continua lendo só o nome da matéria como link. |
| **Foco no teclado** | Contorno de 3 px escuro nas áreas claras e **branco** nas áreas escuras e no cartão índigo. | O foco fica visível em qualquer fundo (WCAG 2.4.7). |
| **Movimento** | Cartões sobem 2 px ao passar o mouse; tudo desligado com `prefers-reduced-motion`. | Feedback sutil sem incomodar quem prefere menos movimento. |
| **Logo** | Quadrado índigo arredondado com o ✓ branco. | Mesma paleta do site. |

### 7.4 Nova copy (mais chamativa)

| Onde | Antes (v3) | Agora (v4) |
|------|-----------|------------|
| Título do Início | Saiba o que revisar antes da prova | **Pare de estudar no escuro.** |
| Subtítulo | Monte o seu plano… e veja, em palavras simples… | Anote o que estudou em menos de um minuto. O StudyPlan mostra qual matéria e qual assunto estão te derrubando, **antes da prova**, não depois da nota. |
| Botão principal | Criar minha conta grátis | **Começar grátis agora →** |
| Como funciona | Como funciona | **Três passos. Um minuto por dia.** "Sem planilha, sem fórmula, sem caderno perdido. Você anota, o StudyPlan calcula." |
| Números do produto | — | **153** matérias prontas · **< 1 min** para registrar · **R$ 0** sem anúncios · **AA** acessível (fatos reais do produto, sem números inventados de usuários) |
| Público | Para universitários, quem trabalha e estuda, concursos e ENEM. | **Para qualquer pessoa que tem uma prova pela frente.** |
| Chamada final | — | **A próxima prova já tem data. E o seu plano?** |
| Criar conta (painel lateral) | — | **Seu próximo 10 começa com um plano.** |
| Entrar | Acesse o seu plano de estudos. | Seu plano está te esperando. / **Bom te ver de volta. Bora estudar?** |
| Painel | Veja onde você está bem e o que estudar agora. | "Você tem 3 matéria(s) pedindo atenção. Comece pela primeira." / "Tudo em dia. Continue no ritmo!" |
| Próxima prova | 07/12/2026 · faltam 10 dias | **10 dias para a prova** + botão **Estudar para essa prova** |

A página inicial ficou **curta**: abertura (com uma ilustração do painel feita em HTML), "Como funciona" em grade e uma chamada final.

### 7.5 Ajuste da paleta: saiu o verde-limão

Na primeira versão do novo design, o destaque era verde-limão `#C8F560` ao lado do azul `#3048E8`. Na avaliação do autor, a mistura não combinou:

| Problema | Explicação |
|----------|------------|
| **Dois focos competindo** | Limão e azul são cores muito saturadas e de famílias opostas. Na mesma tela, as duas chamam o olho ao mesmo tempo, e o aluno não sabe o que é mais importante (fere a hierarquia visual, H8). |
| **Confusão com as cores de situação** | O verde-limão lembra o verde de "Em dia". Uma cor de destaque parecida com uma cor de significado atrapalha a leitura dos selos. |
| **Cansaço visual** | Áreas grandes de limão sobre fundo escuro "vibram" e cansam a vista. |

**Nova regra de cor (60-30-10), com cores análogas da mesma família:**

| Papel | Cor | Uso |
|-------|-----|-----|
| 60% neutro | Fundo `#F5F6FB` e branco | Fundo das páginas e cartões |
| 30% base | Índigo-escuro `#1E1B4B` | Abertura, blocos escuros, rodapé, texto principal |
| 10% ação/destaque | Índigo `#4F46E5` + lavanda `#A5B4FC`/`#C7D2FE`/`#EEF2FF` | Botões, links, cartão da próxima prova, item ativo do menu, palavra em destaque |
| Significado (só nos selos) | Vermelho, amarelo, verde, azul-claro, cinza | Revisar, Atenção, Em dia, Sem exercícios, Sem estudos |

Assim o site tem **uma cor de marca só** (o índigo, em vários tons). O vermelho, o amarelo e o verde aparecem **apenas** quando querem dizer alguma coisa sobre a matéria. Em fundo escuro, o botão principal ficou **branco com texto índigo-escuro** (16:1), no lugar do botão limão.

### 7.6 Copy geral, sem citar matérias ou públicos específicos

A copy não cita mais matérias específicas ("de Cálculo a Direito Civil") nem públicos específicos ("universitários, concursos e ENEM"). O texto fala com **qualquer pessoa que estuda para provas**, e a ilustração do painel usa "Matéria A" e "Matéria B". As matérias específicas continuam só no catálogo, onde são opções de escolha e não propaganda. O mesmo vale para as dicas dos campos, que ficaram gerais: "Comece a digitar o nome da matéria...", "Ex.: capítulo 3, revisão geral...".

### 7.7 Motion na página inicial (testado numa branch separada e aprovado para a produção)

Animações só na página inicial, em arquivos separados (`static/css/motion.css` e `static/js/motion.js`, carregados apenas em `home.html`):

| Movimento | O que faz | Duração |
|-----------|-----------|---------|
| Título | Cada palavra sobe de dentro de uma "máscara", uma depois da outra; um sublinhado lavanda se desenha embaixo de "escuro". | ~1 s |
| Painel ilustrativo | Entra com leve inclinação 3D; os cartões aparecem em sequência; o número de dias conta de 30 até 10; as barras de acerto se enchem. | ~1,5 s |
| Brilho e inclinação | Um brilho suave segue o mouse na abertura e o painel inclina levemente na direção do mouse (só com mouse, não no celular). | enquanto o usuário mexe |
| Rolagem | Os cartões de "Como funciona" surgem quando entram na tela; o 153 conta a partir de 0. | ~0,8 s |
| Interação | A seta do botão principal anda ao passar o mouse; os cartões levantam 4 px; o menu ganha sombra ao rolar. | 0,2 s |

**Cuidados de IHC e acessibilidade:**
- **WCAG 2.2.2:** cada animação roda uma vez; nada fica se mexendo sozinho, e o que acompanha o mouse depende do próprio usuário.
- **WCAG 2.3.1:** nada pisca.
- **Melhoria progressiva:** os estados escondidos só existem quando o JavaScript liga a classe `.motion`. Sem JavaScript, a página aparece completa (conferido: painel com opacidade 1 e contador mostrando 153).
- **Reduzir movimento:** com a opção do sistema ligada, o script não liga a classe `.motion` e o CSS também desliga tudo (conferido no teste).
- **Leitor de tela:** o título dividido em palavras continua sendo lido como uma frase. O painel ilustrativo é `aria-hidden`.
- **Desempenho:** só `transform` e `opacity` são animados (não pesam no navegador), e os eventos do mouse são agrupados com `requestAnimationFrame`.
