import os
os.system('cls')

# Afirmar Que a Variavel "Numeros" é Uma Lista de Variaveis, não uma unica variavel.
numeros = []
# Aqui você pergunta quantos numeros o usuario deseja adcionar.
quantidade = int(input("Digite quantos numeros desejar: "))
# Aqui, você define que UM NUMERO é um dos valores desejados e passados pelo usuario, diferenciando cada valor da lista. E permite que usuario digite quantos numeros quiser.
for i in range(quantidade):
     numero = float(input(f"Digite o {i+1}º número: "))
     numeros.append(numero)

# Efetuação da Média: Sum = soma todos os valores da lista | Len = conta quantos valores tem na lista.
media = sum(numeros) / len(numeros)
print(f'\n A Média entre {numeros} é igual a: {media}!')