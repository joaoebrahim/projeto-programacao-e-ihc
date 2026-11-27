"""
Calcula a nota SUS (System Usability Scale) de um participante.

Uso:
    python docs/ihc/calcular_sus.py 4 2 5 1 4 2 5 1 4 2

Os 10 números são as respostas (de 1 a 5) na ordem das perguntas.
Sem argumentos, o script pergunta uma resposta por vez.
"""

import sys


def nota_sus(respostas):
    if len(respostas) != 10 or any(r < 1 or r > 5 for r in respostas):
        raise ValueError('Informe exatamente 10 respostas, cada uma de 1 a 5.')
    total = 0
    for numero, resposta in enumerate(respostas, start=1):
        if numero % 2 == 1:      # perguntas ímpares (positivas)
            total += resposta - 1
        else:                    # perguntas pares (negativas)
            total += 5 - resposta
    return total * 2.5


def classificar(nota):
    if nota >= 85:
        return 'Excelente'
    if nota >= 73:
        return 'Boa'
    if nota >= 68:
        return 'Acima da média'
    if nota > 50:
        return 'Ok / regular'
    return 'Ruim'


if __name__ == '__main__':
    if len(sys.argv) > 1:
        respostas = [int(x) for x in sys.argv[1:]]
    else:
        respostas = [int(input(f'Resposta da pergunta {i} (1 a 5): ')) for i in range(1, 11)]

    nota = nota_sus(respostas)
    print(f'Nota SUS: {nota:.1f} — {classificar(nota)}')
