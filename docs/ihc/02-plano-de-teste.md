# 2. Plano de teste de usabilidade

## Objetivo

Descobrir se uma pessoa que nunca viu o StudyPlan consegue, **sozinha e no primeiro uso**, criar a conta, cadastrar uma matéria, registrar um estudo e entender o que precisa revisar — e onde ela trava.

## Perguntas de pesquisa

1. O participante encontra como criar a conta e entrar sem ajuda?
2. Ele entende que precisa cadastrar uma matéria antes de registrar um estudo?
3. Os campos do formulário "Registrar estudo" (tempo em minutos, exercícios feitos, exercícios certos) são claros?
4. Ele entende o resultado (acerto em %, selo Revisar/Atenção/Em dia, próxima prova)?
5. Qual a satisfação geral com o sistema (nota SUS)?

## Participantes — 3 grupos

Foram escolhidos 3 perfis diferentes de familiaridade com tecnologia e de relação com estudo, para ver o sistema por ângulos distintos.

| Código | Grupo (perfil) | Quem | Por que este grupo |
|--------|----------------|------|--------------------|
| P1 | **Baixa familiaridade digital** | Mãe | Usa celular para WhatsApp e redes sociais, pouco uso de sites com cadastro. Testa se a linguagem e os passos são simples. |
| P2 | **Estudante (público-alvo)** | Irmã | Estuda e faz provas; representa o usuário principal do StudyPlan. |
| P3 | **Adulto com uso intermediário/avançado** | Cunhado | Usa sistemas web no trabalho; testa eficiência e detalhes que irritam quem já tem prática. |

Dados de cada um (idade, escolaridade, uso de tecnologia) são preenchidos na ficha em `06-registro-das-sessoes.md`. No repositório usamos só **P1, P2 e P3** e o parentesco, nunca o nome completo.

## Tarefas

| # | Tarefa (cenário lido para o participante) | Sucesso quando… |
|---|-------------------------------------------|-----------------|
| T1 | "Você ouviu falar de um site para organizar os estudos. Crie uma conta para você." | Conta criada (aviso verde "Conta criada!") |
| T2 | "Agora entre na sua conta." | Chega ao Painel com "Olá, <nome>!" |
| T3 | "Você tem prova de **Matemática** no dia **15/12/2026**. Coloque essa matéria no site." | Matéria aparece com a data certa |
| T4 | "Ontem você estudou **Frações** por **45 minutos** e fez **10 exercícios**, acertando **6**. Registre esse estudo." | Estudo salvo com os valores certos (acerto 60%) |
| T5 | "Olhando o site, me diga: qual matéria você precisa revisar e quando é a sua próxima prova?" | Responde "Matemática" e "15/12/2026" e explica o "Revisar" |
| T6 | "Terminou por hoje. Saia da sua conta." | Clica em Sair e volta ao Início |

## Métricas

| Métrica | Como medir | Meta |
|---------|-----------|------|
| Taxa de sucesso | Sim / Com ajuda / Não, por tarefa | ≥ 80% "Sim" |
| Tempo por tarefa | Cronômetro do celular, do fim da leitura até o sucesso | T4 < 1 min |
| Erros | Cliques errados, mensagens de erro vistas, voltas | ≤ 1 por tarefa |
| Cliques extras | Cliques além do caminho ideal (`01-fluxo-escolhido.md`) | ≤ 2 no fluxo |
| Facilidade da tarefa (SEQ) | "De 1 (muito difícil) a 7 (muito fácil), como foi essa tarefa?" | Média ≥ 5,5 |
| Satisfação geral (SUS) | Questionário SUS (`05-questionario-sus.md`) | ≥ 68 |
| Falas (think-aloud) | Anotar frases literais de dúvida ou elogio | — |

## Logística

| Item | Definição |
|------|-----------|
| Tipo | Moderado, presencial, um participante por vez |
| Local | Casa da família (ambiente conhecido, sem plateia) |
| Equipamento | Notebook do autor com o site rodando em `http://127.0.0.1:5000`, mouse; P1 pode usar o celular se preferir (registrar qual) |
| Duração | 15 a 20 minutos por pessoa |
| Banco | Apagar `studyplan.db` antes de cada sessão (cada um começa do zero) |
| Moderador | João Ebrahim (lê o roteiro, cronometra e anota) |
| Gravação | Só com autorização no termo (opcional: gravação de tela do notebook) |

## Piloto

Antes das sessões, o autor faz o roteiro sozinho uma vez para conferir se as tarefas funcionam e cronometrar o tempo de referência:

| Tarefa | Tempo do autor (piloto) |
|--------|-------------------------|
| T1 | ___ s |
| T2 | ___ s |
| T3 | ___ s |
| T4 | ___ s |
| T5 | ___ s |
| T6 | ___ s |
