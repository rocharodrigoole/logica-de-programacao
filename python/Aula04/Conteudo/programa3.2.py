# CODIGO FALHO
'''
Programa 01 - Aula04 - 28/04
Prof: Karython Gomes
Turma: 2° Desenvolvimento de Sistemas

Sistema de sorteios 2.0
'''

import random
import os
import time
lista_sorteados = []
lista_nomes = ['Aeronauta Barata', 'Agrícola Beterraba Areia', 'Agrícola da Terra Fonseca', 'Alce Barbuda', 'Amado Amoroso','Amável Pinto', 'Amazonas Rio do Brasil Pimpão', 'America do Sul Brasil','Bizarro Assada Céu Azul do Sol Poente', 'Chevrolet da Silva Ford', 'Colápso Cardíaco da Silva', 'Disney', 'Chaplin Milhomem da Silva', 'Dezêncio Feverêncio de Oitenta e Cinco Dolores', 'Fuertes de Barriga', 'Gato de Notas']

print(30+"_","Bem Vindo ao sistema de sorteios:")

# MENU

while True:
    if not lista_nomes:
        print('A Lista de Nomes está vazia!')
        break

    nome_sorteado = random.choice(lista_nomes)
    lista_nomes.remove(nome_sorteado)
    lista_sorteados.append(nome_sorteado)
    print("\nNomes já sorteados:")
    for nome in lista_sorteados:
         print("-", nome)

for i in range(5,0,-1):
    time.sleep(1)
    os.system('cls')
    print(f'Contagem regressiva... {i}')



print(f'O sorteado foi: {nome_sorteado}')

while True:
    # sorteio aqui

    sortear_novamente = input("Deseja sortear outro nome? (s/n): ")

    if sortear_novamente == 'n':
        break

lista_original = ['Aeronauta Barata', 'Agrícola Beterraba Areia', 'Agrícola da Terra Fonseca', 'Alce Barbuda', 'Amado Amoroso','Amável Pinto', 'Amazonas Rio do Brasil Pimpão', 'America do Sul Brasil','Bizarro Assada Céu Azul do Sol Poente', 'Chevrolet da Silva Ford', 'Colápso Cardíaco da Silva', 'Disney', 'Chaplin Milhomem da Silva', 'Dezêncio Feverêncio de Oitenta e Cinco Dolores', 'Fuertes de Barriga', 'Gato de Notas']
lista_nomes = lista_original.copy()
lista_sorteados.clear()
print("Sorteio reiniciado!")








