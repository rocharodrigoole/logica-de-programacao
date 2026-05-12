"""
1. Crie um programa que o usuario possa digitar quantos numeros quiser 
e ao terminar imptima a lista em ordem crescente.

2. crie um programa que o usuario possa digitar a quantidade desejada de notas de um detemriando 
aluno (nota minima 0 e a maxima 10) e o programan calcula a media desse aluno e ao final imprima 
se o aluno esta aprovado >=7 ou reperovado/recuperação <=5).
"""

# Programa 1:
"""
lista_numeros = []
while True: 
    numerozinhos = float(input("Digite quantos numeros desejar "))
    lista_numeros.append(numerozinhos)
    opcao = input("Deseja adcionar mais? (s - Sim) ou (n - Não)")
    if opcao != "s":
        break
for i in range(len(lista_numeros)):
    print(f'{i+1}° valor da lista: {lista_numeros[i]}')
"""

# Programa 2:

nome = input("Digite o nome do Aluno: ")
turma = input("Digite sua turna:")

nota1 = float(input("Digite sua nota de atividades (max: 6):"))

nota2 = float(input("Digite a sua nota e prova (max: 5)"))

media = nota1 + nota2 / 2

if media >= 7:
    print("Aprovado!")
elif media < 7 and media > 5:
    print("Vish, ficou de recuperação!")
elif media < 5:
    print("Reprovado, até o proximo ano...")
else:
    print("Invalido!")

