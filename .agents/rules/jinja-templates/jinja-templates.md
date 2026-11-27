---
description: Padrões dos templates Jinja2 e partials do StudyPlan.
globs: templates/**/*.html
alwaysApply: false
---

# Templates Jinja2

- Toda página faz `{% extends 'base.html' %}` e preenche os blocos `title` (formato `Nome da página · StudyPlan`) e `content`.
- Reutilizar **partials** de `templates/_partials/`: `navbar.html`, `footer.html`, `mensagens.html` (flash), `erro_form.html` (erro de validação), `situacao.html` (selo), `legenda.html` (o que cada selo significa), `acerto.html` (número + barra) e `form.html` (macros de erro por campo).
- Links e ações sempre com `url_for('nome_da_funcao')`, nunca URL escrita à mão.
- Passar ao `render_template` só as variáveis necessárias. `usuario` e `csrf_token()` já estão disponíveis em todos os templates (context processor).
- Conteúdo digitado pelo usuário: usar `{{ }}` (Jinja2 escapa o HTML). **Proibido** `|safe` em dado do usuário e **proibido** colocar dado do usuário dentro de JavaScript inline (`onclick`, `onsubmit`). Para confirmação, usar `data-confirmar="…"` no `<form>`.
- Formulários POST: `method="post"`, `action="{{ url_for(...) }}"`, `<input type="hidden" name="csrf" value="{{ csrf_token() }}">` e `name` igual ao lido em `request.form`.
- Datas com o filtro `| data_br`, minutos com `| horas` e distância até a prova com `| dias_ate`.
- Campo com erro do servidor: `{% import '_partials/form.html' as f with context %}` e use `class="form-control{{ f.inv('campo') }}" {{ f.attrs('campo', 'id-da-dica') }}` (borda vermelha, `aria-invalid`, `aria-describedby` e foco).
- Situação da matéria vem pronta em `materia.situacao` (`revisar`, `atencao`, `em_dia`, `sem_exercicios`, `sem_estudos`); mostre com `_partials/situacao.html` e explique com `_partials/legenda.html`.
- Toda lista tem **estado vazio** (`{% for %}…{% else %}…{% endfor %}`) com mensagem e botão para a próxima ação.
- Usar classes do Bootstrap e de `static/css/style.css` antes de criar CSS novo.
