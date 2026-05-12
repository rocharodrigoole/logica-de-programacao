lista = ['rodrigo', 'bianca', 'arthur', 'augusto', 'natanael', 'alexandre', 'nicollas', 'pedro', 'falleiros', 'dirleison', 'amanda', 'guilherme', 'gabrielly', 'joão', 'ota', 'caua']

lista.append('paulo')
lista.insert(0, " " "gay")
lista.pop(9)
lista.remove('bianca')
for i in range(len(lista)):
    print(f'{i+1}° valor da lista: {lista[i]}')
lista.sort()
print(lista[0:10])

