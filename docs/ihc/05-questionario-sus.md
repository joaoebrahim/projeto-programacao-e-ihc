# 5. Questionário SUS (System Usability Scale)

Escala criada por John Brooke (1986), uma das mais usadas para medir a usabilidade percebida. Tradução para o português.

**Instrução para o participante:** marque de **1 (discordo totalmente)** a **5 (concordo totalmente)**. Responda rápido, pela primeira impressão.

| # | Afirmação | 1 | 2 | 3 | 4 | 5 |
|---|-----------|---|---|---|---|---|
| 1 | Eu acho que gostaria de usar este site com frequência. | ○ | ○ | ○ | ○ | ○ |
| 2 | Eu achei o site desnecessariamente complicado. | ○ | ○ | ○ | ○ | ○ |
| 3 | Eu achei o site fácil de usar. | ○ | ○ | ○ | ○ | ○ |
| 4 | Eu acho que precisaria da ajuda de uma pessoa técnica para conseguir usar este site. | ○ | ○ | ○ | ○ | ○ |
| 5 | Eu achei que as várias funções do site estão bem integradas. | ○ | ○ | ○ | ○ | ○ |
| 6 | Eu achei que o site tem muitas coisas inconsistentes (que não combinam). | ○ | ○ | ○ | ○ | ○ |
| 7 | Eu imagino que a maioria das pessoas aprenderia a usar este site rapidamente. | ○ | ○ | ○ | ○ | ○ |
| 8 | Eu achei o site muito trabalhoso de usar. | ○ | ○ | ○ | ○ | ○ |
| 9 | Eu me senti muito confiante usando o site. | ○ | ○ | ○ | ○ | ○ |
| 10 | Eu precisei aprender muitas coisas antes de conseguir usar este site. | ○ | ○ | ○ | ○ | ○ |

## Como calcular a nota

1. Perguntas **ímpares** (1, 3, 5, 7, 9): `resposta − 1`
2. Perguntas **pares** (2, 4, 6, 8, 10): `5 − resposta`
3. Somar os 10 valores e multiplicar por **2,5** → nota de **0 a 100**.

Ou usar o script:

```
python docs/ihc/calcular_sus.py 4 2 5 1 4 2 5 1 4 2
```

## Como interpretar

| Nota SUS | Classificação (Bangor et al., 2009) |
|----------|-------------------------------------|
| ≥ 85 | Excelente |
| 73 a 84 | Boa |
| 68 a 72 | Acima da média (68 = média de mercado) |
| 51 a 67 | Ok / regular |
| ≤ 50 | Ruim |

> A nota SUS **não é porcentagem**. Um SUS 70 não quer dizer "70% de usabilidade"; quer dizer "um pouco acima da média de sistemas avaliados".
