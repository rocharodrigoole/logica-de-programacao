# MODULO DE FUNÇÕES, CALCULOS MATEMATICO.
def soma(a,b):
    return a + b

def sub(a,b):
    return a - b

def mult(a,b):
    return a * b

def div(a,b):
    if b != 0:
        return a / b
    else:
        return 'Invalido'
    
    limpa_terminal()
    os.system('cls' if os.name == 'nt' else 'clear')
    