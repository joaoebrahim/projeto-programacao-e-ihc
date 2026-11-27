---
name: teste-usabilidade-ihc
description: Planejar, aplicar e documentar um teste de usabilidade (IHC) de um fluxo do site — tarefas, roteiro do moderador, métricas (sucesso, tempo, erros), think-aloud, questionário SUS e relatório com problemas classificados pelas heurísticas de Nielsen. Use quando o usuário pedir teste com usuários, pesquisa de usabilidade, SUS, heurísticas ou documentação de IHC.
---

# Teste de usabilidade — StudyPlan

Toda a documentação fica em `docs/ihc/`. Arquivos e ordem de uso:

| Arquivo | Quando usar |
|---------|-------------|
| `01-fluxo-escolhido.md` | Antes: define o fluxo testado e o caminho ideal (cliques mínimos) |
| `02-plano-de-teste.md` | Antes: objetivo, perfil dos participantes, métricas, local e equipamento |
| `03-roteiro-moderador.md` | Durante: o que falar, tarefas e perguntas (ler igual para todos) |
| `04-termo-de-consentimento.md` | Durante: assinatura antes de começar |
| `05-questionario-sus.md` | Depois de cada sessão: 10 perguntas SUS |
| `06-registro-das-sessoes.md` | Durante/depois: tempos, erros, falas e notas SUS de cada participante |
| `07-relatorio-de-resultados.md` | Depois de todas: consolidação, problemas, gravidade e melhorias |
| `08-avaliacao-heuristica.md` | Complemento: inspeção do sistema pelas 10 heurísticas de Nielsen |
| `calcular_sus.py` | Calcula a nota SUS a partir das 10 respostas |

## Passo a passo

1. **Fluxo:** escolher 1 fluxo central do produto e escrever o caminho ideal.
2. **Tarefas:** de 3 a 5 tarefas com cenário realista, sem dizer onde clicar ("Você tem prova de Cálculo dia 15/12…", nunca "clique em Nova matéria").
3. **Participantes:** no mínimo 3 pessoas de perfis diferentes (idade, familiaridade com tecnologia). Nielsen: 5 usuários acham ~85% dos problemas; 3 já mostram os mais graves.
4. **Piloto:** testar o roteiro sozinho uma vez para conferir tempos e o banco limpo.
5. **Sessão (15–20 min cada):** consentimento → aquecimento → tarefas com *think-aloud* → SUS → perguntas abertas. O moderador **não ajuda**; se travar mais de 3 min, marcar como "não concluída" e seguir.
6. **Registro:** para cada tarefa anotar sucesso (sim / com ajuda / não), tempo, erros e falas literais.
7. **SUS:** `python docs/ihc/calcular_sus.py 4 2 5 1 4 2 5 1 4 2` → nota de 0 a 100 (média de mercado = 68).
8. **Análise:** listar problemas, ligar cada um a uma heurística de Nielsen e dar gravidade (0 a 4).
9. **Melhorias:** propor correção para cada problema de gravidade ≥ 2; corrigir no código e citar o commit no relatório.

## Gravidade (Nielsen)

| Nota | Significado |
|------|-------------|
| 0 | Não é problema de usabilidade |
| 1 | Cosmético — corrigir se sobrar tempo |
| 2 | Pequeno — baixa prioridade |
| 3 | Grande — alta prioridade |
| 4 | Catástrofe — corrigir antes de lançar |

## Regras

- **Os dados do relatório têm que vir de sessões que aconteceram de verdade.** Nunca inventar tempos, falas ou notas.
- Não usar nome completo dos participantes no repositório público: usar P1, P2, P3 + parentesco/perfil.
- Não gravar áudio/vídeo sem autorização marcada no termo.
