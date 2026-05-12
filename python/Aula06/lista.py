# REGRAS DO USO DE LISTA [] no PYTHON:
lista = ['gomes','fulano', 'ciclano', 'beltrano', 'maria', 'joão', 'pedro']

print(lista)

# Imprimindo valor especifico da lista
print(lista[0])

# Imprimindo o último valor da lista
print(lista[-1])

# Imprimindo intervalo da Lista
print(lista[0:3])
print()

lista.append('karython') # Adicionando um valor no final da lista
lista.insert(0, 'ze') # Adicionando um valor em uma posição especifica da lista
lista.remove('ciclano') # Removendo um valor da lista
lista.pop() # Removendo o ultimo valor da lista 

# Ordenar essa lista
lista.sort()

# Inserindo varios valores na lista
lista.extend(['ana', 'beatriz', 'david', 'roberto'])

for i in range(len(lista)):
    print(f'{i+1}° valor da lista: {lista[i]}')

# removendo itens da lista
print(f'Lista andes de remover: {lista}')

# pop . remove pelo indice
lista.pop(0) # Remove o primeiro item da lista
print(f'Lista depois de remover o primeiro item: {lista}')

lista_numeros = [n for n in range(1, 11)]
print(lista_numeros)

# removendo intervalos da lista
del lista_numeros[0:5] # Remove os 5 primeiro itens da lista

lista_nomes = ['gomes','fulano', 'ciclano', 'beltrano', 'maria', 'joão', 'pedro']

# alterando valor da lista:
lista_nomes[1] = 'lucas' 
print(lista_nomes)

numeros =[1,2,3,4,5,6,7,8,9,10]
for i in range(len(numeros)):
    if numeros[i] > 5:
        numeros[i] = numeros[i] * 2
print(numeros)

# List Compreheision - Criar uma nova lista a partir de uma existente, aplicando uma condição ou transformação em cada elemento.
numeros = [n * 2 if n > 20 else n for n in numeros]
print(numeros)