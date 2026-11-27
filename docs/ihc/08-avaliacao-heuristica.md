# 8. Avaliação heurística (Nielsen)

Inspeção do StudyPlan pelas **10 heurísticas de usabilidade de Jakob Nielsen**, feita pelo autor no fluxo de `01-fluxo-escolhido.md`, antes do teste com usuários. Serve para comparar: o que a inspeção previu × o que os participantes realmente sentiram (`07-relatorio-de-resultados.md`).

Gravidade: 0 (não é problema) · 1 (cosmético) · 2 (pequeno) · 3 (grande) · 4 (catástrofe).

> **Versão avaliada:** esta inspeção foi feita na versão 2 do site, antes da pesquisa e do redesenho. As cores e telas citadas aqui são dessa versão. O que mudou depois, e por quê, está em `docs/analise-funcionalidades.md`.

## Como o sistema atende cada heurística

| # | Heurística | Como o StudyPlan atende | Problemas encontrados |
|---|------------|-------------------------|-----------------------|
| H1 | **Visibilidade do status do sistema** | Aviso verde depois de cada ação ("Matéria cadastrada", "Estudo registrado: Frações (6 de 10 certos)"); botão "Salvando..." no registro; página atual destacada no menu; nome do aluno no menu quando logado. | — |
| H2 | **Correspondência com o mundo real** | Linguagem do aluno: "matéria", "prova", "acertos"; datas no formato brasileiro (dd/mm/aaaa); tempo exibido como "1 h 30 min". | A1 |
| H3 | **Controle e liberdade do usuário** | Botão Cancelar no formulário de matéria; breadcrumb "Minhas matérias > …"; excluir estudo errado; Sair em qualquer página. | A2 |
| H4 | **Consistência e padrões** | Mesmo layout de formulário em todas as telas; botão principal sempre azul e à esquerda; selo de situação igual em Painel, Matérias e Detalhe; Bootstrap segue padrões conhecidos da web. | — |
| H5 | **Prevenção de erros** | Confirmação antes de excluir; certos > feitos bloqueado no navegador e no servidor; data de hoje e matéria já preenchidas; botão desativado para não registrar duas vezes. | A3 |
| H6 | **Reconhecer em vez de lembrar** | Matéria escolhida numa lista (não digitada); dicas fixas embaixo dos campos ("1 hora = 60 minutos", "Se não fez exercícios, coloque 0"); legenda dos selos na página Matérias. | — |
| H7 | **Flexibilidade e eficiência** | Botão "Registrar estudo" no Painel, no menu e no detalhe da matéria (já com a matéria escolhida); depois do login volta para a página que o aluno tentou abrir. | A4 |
| H8 | **Design estético e minimalista** | Só os campos necessários; colunas menos importantes somem no celular; painel com 3 números e 1 tabela. | — |
| H9 | **Ajudar a reconhecer, diagnosticar e corrigir erros** | Mensagens em português dizendo o que fazer ("As senhas não são iguais. Digite a mesma senha nos dois campos."); campos preenchidos são mantidos quando há erro. | A5 |
| H10 | **Ajuda e documentação** | Painel vazio com guia em 3 passos; seção "Como funciona" no Início; conta de demonstração indicada na tela Entrar. | — |

## Problemas encontrados na inspeção

| # | Problema | Tela | Heurística | Gravidade | Recomendação |
|---|----------|------|------------|-----------|--------------|
| A1 | O tempo é pedido em **minutos**, mas muita gente pensa em horas ("estudei 1 hora e meia"). Pode gerar erro de conta. | Registrar estudo | H2 | 2 | Manter a dica "1 hora = 60 minutos" e observar no teste; se confundir, trocar por dois campos (horas + minutos). |
| A2 | Não dá para **editar** um estudo já registrado — se errar, precisa excluir e registrar de novo. | Detalhe da matéria | H3 | 2 | Implementar edição de estudo (requisito EST-07 do PRD). |
| A3 | O botão **Limpar** fica ao lado de **Registrar estudo** e apaga tudo sem perguntar. | Registrar estudo | H5 | 2 | Remover o botão Limpar ou trocar por "Cancelar" (volta sem apagar). |
| A4 | Depois de **criar a conta** o aluno ainda precisa digitar a senha de novo para entrar. É um passo a mais no primeiro uso. | Criar conta → Entrar | H7 | 1 | Avaliar entrar automaticamente após o cadastro (o e-mail já vem preenchido, o que reduz o esforço). |
| A5 | O erro do servidor aparece no **topo do formulário**, não ao lado do campo errado; em telas pequenas pode passar despercebido. | Formulários | H9 | 1 | Destacar o campo com erro (`is-invalid` do Bootstrap) e levar o foco até ele. |
| A6 | Não existe "esqueci minha senha". | Entrar | H9 / H3 | 2 | Fora do escopo desta versão (PRD seção 7); deixar registrado. |

## Acessibilidade (WCAG 2.1 AA) — conferência rápida

| Critério | Situação |
|----------|----------|
| 1.1.1 Conteúdo não textual | Logo com `alt=""` (o nome está ao lado), ícones com `aria-hidden`, botão de excluir com `aria-label` completo. ✔ |
| 1.3.1 Informação e relações | `label for` em todos os campos, tabelas com `caption` e `th scope`, um `h1` por página. ✔ |
| 1.4.1 Uso de cor | Situação sempre escrita (Revisar/Atenção/Em dia), não só cor. ✔ |
| 1.4.3 Contraste | Azul `#0a58ca` no branco = 6,4:1 e no fundo `#f2f4f7` = 5,8:1 (mínimo 4,5:1). ✔ |
| 2.1.1 Teclado | Tudo funciona com Tab/Enter; link "Pular para o conteúdo". ✔ |
| 2.4.7 Foco visível | Contorno preto de 3 px. ✔ |
| 2.5.5 Tamanho do alvo | Botões e links do menu com ~44 px de altura. ✔ |
| 3.3.1 / 3.3.2 Erros e rótulos | Campos obrigatórios com `*` explicado em texto, dicas com `aria-describedby`, erro com `role="alert"`. ✔ |
| 4.1.3 Mensagens de status | Avisos de sucesso com `aria-live="polite"`. ✔ |

## O que observar no teste com usuários

A inspeção sugere prestar atenção principalmente em:

1. **T4 (registrar estudo):** se a pessoa converte as horas em minutos certo (A1) e se clica em "Limpar" sem querer (A3).
2. **T2 (entrar):** se estranha ter que digitar a senha de novo logo depois de criar a conta (A4).
3. **T5 (painel):** se entende "acerto" e o selo "Revisar" sem explicação.
