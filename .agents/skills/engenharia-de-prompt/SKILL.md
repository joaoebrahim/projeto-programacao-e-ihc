---
name: engenharia-de-prompt
description: Escrever prompts claros para o agente de IA trabalhar neste projeto (papel, tarefa, contexto, formato, restrições), com as técnicas zero-shot, few-shot, chain-of-thought e role prompt vistas na Aula 01. Use ao pedir uma nova página, rota, correção de bug ou documento ao agente.
---

# Engenharia de prompt para o StudyPlan

Base: Aula 01 (Engenharia de Prompt) e Aula 02 (Antigravity). O agente não adivinha a intenção — ele responde ao que foi escrito.

## Anatomia do prompt

| Parte | Pergunta | Exemplo no projeto |
|-------|----------|--------------------|
| Papel | Quem o agente deve ser? | "Atue como um desenvolvedor Flask sênior que ensina alunos do 3º período." |
| Tarefa | O que fazer (verbo de ação)? | "Crie a rota e o template para editar um estudo." |
| Contexto | O que ele precisa saber? | "Siga `AGENTS.md`, as rules de `.agents/rules` e o PRD em `docs/prd/` (requisito EST-07)." |
| Formato | Como entregar? | "Altere `main.py` e crie `templates/estudo_form.html`; no fim liste os arquivos mudados." |
| Restrições | O que evitar? | "Sem ORM, sem novas dependências, textos em português, WCAG 2.1 AA." |

## Molde (copiar e preencher)

```
Atue como <papel>.
Tarefa: <o que fazer>.
Contexto: projeto StudyPlan (Flask + Jinja2 + Bootstrap + SQLite). Leia AGENTS.md,
.agents/rules/ e o requisito <ID> em docs/prd/.
A entrega deve ter:
  - <item 1>
  - <item 2>
Restrições: <o que não fazer>.
Antes de codar, mostre um plano curto em passos.
```

## Técnicas

- **Zero-shot:** pedidos simples e diretos ("Corrija o erro de digitação no título da página Sobre.").
- **Few-shot:** quando o formato importa, dar 1–2 exemplos ("Escreva as mensagens de erro no mesmo estilo de: 'Digite o nome da matéria.' / 'A data da prova não é válida.'").
- **Chain-of-thought:** para bug ou cálculo ("Pense passo a passo: por que o acerto do painel dá 0% quando a matéria tem estudos? Mostre cada etapa antes da correção.").
- **Role prompt:** para revisão ("Você é um avaliador de IHC. Avalie o formulário Registrar estudo pelas 10 heurísticas de Nielsen.").

## Boas práticas

- Um pedido por vez; pedidos grandes viram passos (Planning → execução → revisão).
- Citar o arquivo e o requisito do PRD.
- Pedir para rodar e testar (ex.: abrir no navegador, testar com a conta demo).
- **Auditar o output:** ler o diff antes de aceitar; a IA pode inventar passos plausíveis e errados.
