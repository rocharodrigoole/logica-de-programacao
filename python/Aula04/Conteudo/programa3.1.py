'''
Programa 01 - Aula04 - 28/04
Prof: Karython Gomes
Turma: 2° Desenvolvimento de Sistemas

Sistema de sorteios 1.0
'''

import os
import random
os.system

lista_nomes = ['Aeronauta Barata', 'Agrícola Beterraba Areia', 'Agrícola da Terra Fonseca', 'Alce Barbuda', 'Amado Amoroso','Amável Pinto', 'Amazonas Rio do Brasil Pimpão', 'America do Sul Brasil','Bizarro Assada Céu Azul do Sol Poente', 'Chevrolet da Silva Ford', 'Colápso Cardíaco da Silva', 'Disney', 'Chaplin Milhomem da Silva', 'Dezêncio Feverêncio de Oitenta e Cinco Dolores', 'Fuertes de Barriga', 'Gato de Notas']
lista_sorteados = []
sorteados = 0
while sorteados <5:
    nome_sorteado = random.choice(lista_nomes)
    print(f'sorteado: {nome_sorteado}')
    lista_sorteados.append(nome_sorteado)
    lista_nomes.remove(nome_sorteado)
    sorteados += 1

    print(f'lista antes de remover {len(lista_nomes)}')

    print(f'lista atualizada {len(lista_nomes)}')

    print(f'lista de sorteados {len(lista_sorteados)}')

print("Fim do Programa!")





