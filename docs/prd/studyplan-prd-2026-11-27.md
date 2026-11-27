# Documento de Requisitos de Produto (PRD) — StudyPlan

**Versão:** 2.0
**Data:** 27 de novembro de 2026
**Arquivo:** `docs/prd/studyplan-prd-2026-11-27.md`
**Autor:** João Ebrahim
**Contexto:** Aplicação web das disciplinas de Laboratório de Programação III e Interação Humano-Computador — CESMAC, Sistemas de Informação (Flask, Jinja2, Bootstrap 5, SQLite).

---

## 1. Visão do produto

O StudyPlan é um site open source em que o aluno **cria uma conta**, **cadastra as matérias do semestre** com a data da prova e **registra cada sessão de estudo** (tempo, assunto, exercícios feitos e exercícios certos). Com esses dados o site mostra o **aproveitamento por matéria** e um **painel com o que revisar** antes das provas.

O foco técnico é praticar arquitetura cliente-servidor, rotas HTTP, templates no servidor, sessões/autenticação e CRUD com persistência. O foco de IHC é um fluxo curto, mensagens claras e acessibilidade (WCAG 2.1 AA).

---

## 2. Problema e público

| Item | Descrição |
|------|-----------|
| Problema | O aluno estuda várias matérias ao mesmo tempo e não sabe se está aprendendo. Muitos só descobrem o que não sabem no dia da prova. |
| Público principal | Alunos de graduação (18 a 30 anos) que estudam pelo celular e pelo computador. |
| Público secundário | Qualquer pessoa que estuda para provas ou concursos e quer medir o próprio desempenho. |
| Proposta de valor | Registrar um estudo em menos de um minuto e ver, em palavras (Revisar, Atenção, Em dia), onde focar. |

---

## 3. Objetivos

- Permitir cadastro e login com segurança básica (senha em hash, e-mail único, sessão com cookie protegido).
- Guardar matérias e estudos de cada aluno em banco de dados, sem que um aluno veja os dados de outro.
- Calcular automaticamente tempo estudado, percentual de acerto e próxima prova.
- Manter a interface simples, em português, acessível e funcional no celular.

---

## 4. Escopo funcional

### 4.1 Cadastrar (criar conta)

| ID | Requisito | Prioridade | Status |
|----|-----------|------------|--------|
| REG-01 | Formulário com nome, e-mail, senha e confirmação de senha (POST `/cadastro`). | Alta | Feito |
| REG-02 | Validações no servidor: campos obrigatórios, e-mail em formato aceitável, senha com no mínimo 6 caracteres, senhas iguais. | Alta | Feito |
| REG-03 | Senha guardada apenas como hash (`generate_password_hash` do Werkzeug), nunca em texto puro. | Alta | Feito |
| REG-04 | E-mail único (`UNIQUE` no banco); conflito mostra mensagem clara. | Alta | Feito |
| REG-05 | Sucesso redireciona para Entrar com o e-mail já preenchido e aviso de conta criada. | Média | Feito |
| REG-06 | Campos preenchidos são mantidos quando há erro (o usuário não digita tudo de novo). | Média | Feito |

**Critério de aceitação:** um novo aluno cria a conta uma única vez por e-mail; tentar de novo com o mesmo e-mail mostra "Este e-mail já tem conta".

### 4.2 Entrar e Sair (autenticação)

| ID | Requisito | Prioridade | Status |
|----|-----------|------------|--------|
| AUTH-01 | Formulário com e-mail e senha (POST `/entrar`). | Alta | Feito |
| AUTH-02 | Mensagem genérica "E-mail ou senha incorretos" (não revela se o e-mail existe). | Alta | Feito |
| AUTH-03 | Login certo cria a sessão (`session['usuario']`) e leva ao Painel ou à página que o aluno tentou abrir. | Alta | Feito |
| AUTH-04 | Cookie da sessão com `HttpOnly`, `SameSite=Lax`, `Secure` em produção e validade de 1 dia. | Alta | Feito |
| AUTH-05 | Botão "Sair" (POST `/sair`) limpa a sessão e volta ao Início. | Média | Feito |
| AUTH-06 | Páginas públicas (Início, Sobre, Entrar, Criar conta) abrem sem login. | Alta | Feito |
| AUTH-07 | Formulários POST protegidos com token CSRF guardado na sessão. | Média | Feito |

**Critério de aceitação:** o aluno entra uma vez e continua logado entre as páginas até clicar em Sair ou a sessão expirar. Detalhes em `docs/autenticacao-sessions-cookies.md`.

### 4.3 Meu perfil

| ID | Requisito | Prioridade | Status |
|----|-----------|------------|--------|
| PROF-01 | Só para quem está logado; visitante é levado para Entrar. | Alta | Feito |
| PROF-02 | Mostra nome, e-mail e data de criação da conta. | Alta | Feito |
| PROF-03 | Mostra totais: matérias, estudos registrados e tempo total. | Baixa | Feito |
| PROF-04 | Menu mostra o primeiro nome do aluno e o botão Sair quando logado. | Média | Feito |

### 4.4 Matérias (somente logado)

| ID | Requisito | Prioridade | Status |
|----|-----------|------------|--------|
| MAT-01 | **Listar** as matérias do aluno com professor, prova, tempo, acerto e situação (`/materias`). | Alta | Feito |
| MAT-02 | **Criar** matéria: nome (obrigatório), professor e data da prova (opcionais). | Alta | Feito |
| MAT-03 | **Ver detalhe** com resumo e histórico de estudos (`/materia/<id>`). | Alta | Feito |
| MAT-04 | **Editar** matéria (só o dono). | Alta | Feito |
| MAT-05 | **Excluir** matéria com confirmação; apaga também os estudos dela. | Alta | Feito |
| MAT-06 | Acessar a matéria de outro aluno pela URL retorna 404. | Alta | Feito |
| MAT-07 | Lista vazia mostra mensagem e botão para cadastrar a primeira matéria. | Média | Feito |

### 4.5 Estudos (somente logado)

| ID | Requisito | Prioridade | Status |
|----|-----------|------------|--------|
| EST-01 | **Registrar** estudo: matéria, data, tempo (min), assunto, exercícios feitos, exercícios certos e observações. | Alta | Feito |
| EST-02 | Validação no servidor e no navegador: certos não pode passar de feitos; tempo entre 1 e 600 min. | Alta | Feito |
| EST-03 | Data de hoje vem preenchida; vindo do detalhe da matéria, a matéria já vem escolhida. | Média | Feito |
| EST-04 | Botão mostra "Salvando..." e fica desativado para não registrar duas vezes. | Média | Feito |
| EST-05 | **Excluir** estudo com confirmação. | Média | Feito |
| EST-06 | Sem matérias, a página explica que é preciso cadastrar uma antes. | Média | Feito |
| EST-07 | Editar um estudo já registrado. | Baixa | Próxima versão |

### 4.6 Painel

| ID | Requisito | Prioridade | Status |
|----|-----------|------------|--------|
| PAI-01 | Mostrar tempo total estudado, acerto geral e próxima prova (a mais próxima a partir de hoje). | Alta | Feito |
| PAI-02 | Tabela "O que revisar" com matérias abaixo de 80% de acerto ou sem registros. | Alta | Feito |
| PAI-03 | Primeiro acesso (sem matérias) mostra um guia em 3 passos. | Média | Feito |

### 4.7 Regras de negócio

| Regra | Definição |
|-------|-----------|
| Acerto | `exercícios certos ÷ exercícios feitos × 100`, arredondado. |
| Situação | **Sem registros**: nenhum exercício · **Revisar**: < 70% · **Atenção**: 70% a 79% · **Em dia**: ≥ 80%. |
| Próxima prova | Menor data de prova que seja hoje ou depois. |
| Dono dos dados | Toda consulta filtra por `usuario_id` da sessão. |

---

## 5. Requisitos não funcionais

| Área | Descrição |
|------|-----------|
| Segurança | Senha com hash; cookie `HttpOnly` + `SameSite=Lax` (+ `Secure` com HTTPS); `SECRET_KEY` no `.env`; token CSRF; consultas SQL com parâmetros `?` (sem SQL injection); Jinja2 escapa o HTML (sem XSS). |
| Usabilidade | Mensagens em português simples; estados de erro, sucesso, vazio e carregando em todas as telas com formulário. |
| Acessibilidade | WCAG 2.1 AA: contraste ≥ 4.5:1, `label` em todos os campos, foco visível, link "Pular para o conteúdo", área de toque de 44 px, cor nunca é a única informação. |
| Responsividade | Funciona de 320 px (celular) até telas grandes (Bootstrap 5). |
| Dados | SQLite (`studyplan.db`), chaves estrangeiras com `ON DELETE CASCADE`. |
| Desempenho | Adequado para uso acadêmico (dezenas de usuários). |

---

## 6. Fluxo principal (usado no teste de usabilidade)

```
Início → Criar conta → Entrar → Painel (guia) → Nova matéria → Detalhe da matéria
       → Registrar estudo → Detalhe atualizado → Painel ("O que revisar")
```

O teste com usuários desse fluxo está documentado em `docs/ihc/`.

---

## 7. Fora do escopo (esta versão)

- Recuperação de senha por e-mail.
- Editar dados da conta (nome, e-mail, senha) e excluir a conta.
- Gráficos de evolução ao longo do tempo.
- Lembretes por e-mail ou notificação.
- Compartilhar o plano com colegas ou professores.
- API REST para aplicativo de celular.

---

## 8. Métricas de sucesso

| Métrica | Meta |
|---------|------|
| Fluxo completo (cadastro → login → matéria → estudo → painel) sem erro crítico | 100% |
| Taxa de sucesso das tarefas no teste de usabilidade | ≥ 80% |
| Nota SUS média no teste de usabilidade | ≥ 68 (acima da média) |
| Tempo para registrar um estudo | < 1 minuto |
| Lighthouse Acessibilidade | ≥ 90 |

---

## 9. Dependências e riscos

| Item | Observação |
|------|------------|
| Python 3.12+ e Flask 3 | Ver `requirements.txt`. |
| Bootstrap pelo CDN | Sem internet, o site funciona mas fica sem estilo. |
| SQLite | Arquivo local; para muitos usuários ao mesmo tempo seria preciso trocar por PostgreSQL. |
| Sessão no cookie | O Flask guarda os dados da sessão no próprio cookie (assinado, não criptografado). Por isso só guardamos id, nome e e-mail — nunca a senha. |

---

## 10. Glossário

| Termo | Significado |
|-------|-------------|
| Autenticação | Provar quem você é (login com e-mail e senha). |
| Autorização | Decidir o que você pode fazer (ex.: só o dono edita a matéria). |
| Sessão | Dados que o servidor lembra sobre o usuário entre uma página e outra. |
| Cookie | Pequeno texto que o servidor manda e o navegador devolve em toda requisição. |
| Hash | Transformação de mão única da senha; não dá para voltar à senha original. |
| CSRF | Ataque em que outro site tenta enviar um formulário em seu nome. |
| Estudo | Uma sessão de estudo registrada (data, tempo, assunto, exercícios e acertos). |

---

*Documento do projeto StudyPlan — CESMAC · Sistemas de Informação · 2026.2.*
