"""
sistema: calculadora
"""

print(30*"-", "Calculadora", 30*"-")
num1 = int (input('Digite o primeiro numero: '))
num2 = int (input('Digite o segundo numero:'))

print("1. Soma")
print("2. Subtração")
print("3. Multiplicação")
print("4. Divisão")
opcao = input('Digite a operação desejada: (+,-,/,*) ')

match opcao:
    case '+':
        resultado = num1 + num2
        print(f'{num1} + {num2} = {resultado}')
    case '-':
        resultado = num1 - num2
        print(f'{num1} - {num2} = {resultado}')
    case '*':
        resultado = num1 * num2
        print(f'{num1} * {num2} = {resultado}')
    case '/':
        if num1 != 0 and num2 != 0:
            resultado = num1 / num2
            print(f'{num1} / {num2} = {resultado}')
        else:
            print("Não é possivel dividir por zero!")
        resultado = num1 / num2
        print(f'{num1} / {num2} = {resultado}')
    
    case '_':
        print("Dgite um numero valido!")


