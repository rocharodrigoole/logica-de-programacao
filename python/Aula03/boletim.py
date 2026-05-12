# NOTE : Boletim Escolar 2.0
import os


os.system("cls")

print("Boletim Escolar")

lista_notas = []
nome : str = input("Digite o nome do aluno: ").title()
curso : str = input ("Digite o curso: ").upper()

while True:
    nota = input("Digite uma nota: ")
    nota = float(nota)
    lista_notas.append(nota)

    opcao = input("Deseja adcionar mais notas? (s - Sim | n - Não) ")

    if opcao == "s":
        continue
    elif opcao == "n":
        break
    else:
        print("Opção inválida!")

media = sum(lista_notas) / len(lista_notas)

print(media)
