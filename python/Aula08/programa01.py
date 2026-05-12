import modulo as ma
# CALCULADORA 
if __name__ == '__main__':
    while True:
        print("Calculadora")
        print("1.Somar")
        print("2.Subtrair")
        print("3.Multiplicar")
        print("4.Dividir")
        print("5.Sair")

        opcao = input("Digite a opção desejada: ")
        match opcao:
            case '1':
                print("------- SOMA -------")
                num1 = int(input("Digite o primeiro numero: "))
                num2 = int(input("Digite o segundo numero: "))
                resultado = ma.soma(num1, num2)
                print(f"Resultado: {resultado}")
            
            
            case '2':
                print("------- SUBTRAÇÃO -------")
                num1 = int(input("Digite o primeiro numero: "))
                num2 = int(input("Digite o segundo numero: "))
                resultado = ma.sub(num1, num2)
                print(f"Resultado: {resultado}")
            
            
            case '3':
                print("------- MULTIPLICAÇÃO -------")
                num1 = int(input("Digite o primeiro numero: "))
                num2 = int(input("Digite o segundo numero: "))
                resultado = ma.mult(num1, num2)
                print(f"Resultado: {resultado}")
            
            
            case '4':
                print("------- DIVISÃO -------")
                num1 = int(input("Digite o primeiro numero: "))
                num2 = int(input("Digite o segundo numero: "))
                resultado = ma.div(num1, num2)
                print(f"Resultado: {resultado}")
            
            
            case '5':
                ma.limpa_terminal()
                break
            case _:
                print("Opção invalida!")

