# função com parametro e retorno
def nome_funcao(a, b, c):
    print('Olá mundo!')
    return a, b, c
# chamando a funcao e armazenando o valor em uma variavel
# x = função_segundo_grau(1,2,3,)
# print(x)

x = nome_funcao(1, 2, 3)
print(x)

def soma(a,b):
    resultado = a + b
    return resultado

num1 = int(input("Digite um numero qualquer: "))
num2 = int(input("Digite outro numero: "))
resultado = soma(num1, num2)
print(resultado)

def mostrar_msg():
    print('Olá mundo das funções!')

    mostrar_msg()

def mostrar_saudacao(nome):
    print(f'Olá {nome}, seja bem-vindo!')

mostrar_saudacao('Rodrigo')

# função recursiva
def fatorial(n):
    # n!
    return 1 if n == 0 else n * fatorial(n-1)

# função lambida
import os

somar = lambda x, y,: x + y
limpar = lambda: os.system("cls" if os.name == "nt" else "clear")

# alogoritmo principal
if __name__ == "__main__":
    try:
        x = int(input("Digite um numero: "))
        y = int(input("Digite outro numero: "))
        result = somar(x, y)

        limpar()
        print(f"O resultado da soma é: {result}.")
    except Exception as e:
        print(f"Não foi possivel somar. {e}.")