---
description: Ao editar frontend (templates Jinja2, CSS/JS em static), aplicar WCAG 2.1 AA e o checklist da skill wcag-21-aa-testing.
globs: templates/**/*.html,static/**/*
alwaysApply: false
---

# Frontend → acessibilidade (WCAG 2.1 AA)

Qualquer mudança em **`templates/`** ou **`static/`** deve seguir integralmente a skill do projeto **`wcag-21-aa-testing`**: ler `.agents/skills/wcag-21-aa-testing/SKILL.md` e usar como checklist de trabalho — não apenas sugestões opcionais.

## Pontos obrigatórios (resumo)

- **Contraste:** texto comum ≥ 4.5:1; texto grande ≥ 3:1 (**1.4.3**). Usar as variáveis `--sp-*` de `style.css`, já conferidas. Cor de marca é só o índigo (vários tons); vermelho/amarelo/verde só nos selos de situação. Em cartão escuro use `.card-escuro`/`.bloco-escuro` (o CSS já troca as cores de texto secundário e rótulo).
- **Teclado:** tudo funciona com Tab, Shift+Tab, Enter e Espaço; foco sempre visível (contorno de 3 px escuro no claro e branco no escuro) (**2.1.1**, **2.4.7**). Manter o link "Pular para o conteúdo".
- **Imagens e ícones:** `alt` descritivo, ou `alt=""` se decorativa; ícones do Bootstrap Icons com `aria-hidden="true"` quando há texto ao lado; botão só com ícone precisa de `aria-label` (**1.1.1**).
- **Formulários:** todo campo com `<label for>`; dicas e erros ligados com `aria-describedby`; obrigatório indicado com texto (`*` + frase "Os campos com * são obrigatórios"), não só com cor (**3.3.1**, **3.3.2**).
- **Estrutura:** um `h1` por página, sem pular níveis; `nav`, `main`, `footer`; tabelas com `<caption>` e `<th scope="col">` (**1.3.1**).
- **Cor:** situação da matéria sempre com palavra (Revisar/Atenção/Em dia), nunca só a cor (**1.4.1**).
- **Layout:** utilizável em 320 px e com zoom de 200%; área de toque mínima de 44 px em botões e links do menu.
- **Mensagens dinâmicas:** avisos com `role="status"`/`aria-live="polite"` (sucesso) e `role="alert"` (erro).

Nova imagem, link, botão, formulário ou bloco de layout: revisar esse resumo antes de concluir o commit ou a tarefa.
