# 1. Fluxo escolhido

## Fluxo: "Primeiro uso — do cadastro ao que revisar"

É o fluxo mais importante do StudyPlan: se a pessoa não consegue fazer isto sozinha no primeiro uso, ela não volta. Ele passa por todas as partes principais do sistema (autenticação, cadastro de dados, registro de estudo e painel).

```
[Início] → Criar conta → [Entrar] → [Painel vazio com guia]
        → Cadastrar a primeira matéria → [Detalhe da matéria]
        → Registrar estudo → [Detalhe atualizado]
        → Painel → tabela "O que revisar"
```

## Caminho ideal (menor número de ações)

| Passo | Tela | Ação esperada | Cliques mínimos |
|-------|------|---------------|-----------------|
| 1 | Início (`/`) | Clicar em **Criar conta grátis** (ou **Criar conta** no menu) | 1 |
| 2 | Criar conta (`/cadastro`) | Preencher nome, e-mail, senha e confirmação → **Criar conta** | 1 |
| 3 | Entrar (`/entrar`) | E-mail já vem preenchido; digitar a senha → **Entrar** | 1 |
| 4 | Painel (`/painel`) | Clicar em **Cadastrar a primeira matéria** | 1 |
| 5 | Nova matéria (`/materias/nova`) | Nome + data da prova → **Cadastrar matéria** | 1 |
| 6 | Detalhe da matéria (`/materia/<id>`) | Clicar em **Registrar estudo** (matéria já vem escolhida) | 1 |
| 7 | Registrar estudo (`/registrar`) | Tempo, assunto, exercícios e certos → **Registrar estudo** | 1 |
| 8 | Detalhe da matéria | Ver acerto e situação; clicar em **Painel** no menu | 1 |
| 9 | Painel | Ler a tabela **O que revisar** e o card **Próxima prova** | 0 |

**Total ideal:** 8 cliques em botões/links (sem contar digitação) · tempo de referência do autor (piloto): preencher em `02-plano-de-teste.md`.

## Telas envolvidas

`home.html` · `cadastro.html` · `entrar.html` · `painel.html` · `materia_form.html` · `materia.html` · `registrar.html`

## Por que este fluxo

- Cobre os 3 requisitos centrais do PRD: autenticação (AUTH), matérias (MAT) e estudos (EST), terminando no painel (PAI).
- Tem formulários com validação (onde mais acontecem erros de usuário).
- Mede se a linguagem do site (situação "Revisar / Atenção / Em dia", "acerto", "tempo em minutos") é entendida por quem não é da área.
