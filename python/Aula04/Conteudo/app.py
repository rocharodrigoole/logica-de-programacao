# for

# laço de for, ele é finito: quando eu sei o numero de repetições
frutas = ['melancia', 'abacaxi', 'melão', 'pera']
fruta = 'melancia'

for f in frutas:
    print(f)
    
# for i in frutas
# print(f)

# O primeiro numero é sempre 0 e o ultimo numero é sempre o numero de itens da Lista - 1

# for range(inicio, fim, salto)


# for _ in range(1, 20, 2):
# print("Repeti")

num = int(input("Digite um numero para saber a sua tabuada: "))
for i in range(11):
    print(f"{i} x {num} = {i * num}")