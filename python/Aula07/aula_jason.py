"""
Manipulação de arquivos em Jason: percorrer meus diretorios, encontrar arquivos, passar o comando de abertura de arquivo, passar comando de ação


modos de ação:
- "r" - leitura do arquivo
- "w" - escrita do arquivo (sobrescreve o conteúdo existente)
- "a" - adiciona ao arquivo 
- "x" - cria um novo arquivo 
- "b" - modo binário (para arquivos não-texto)
- "t" - modo texto


"""
#escrevendo arquivo
arquivo = open("dados.txt", "w") #cria um arquivo chamado dados.txt e abre para escrita
arquivo.write("Oi mundo bom dia quer tomar um cafe?") #escreve uma linha no arquivo
arquivo.close() #fecha o arquivo para garantir que os dados sejam salvos corretamente

#lendo aqruivo
arquivo = open("dados.txt", "r") #abre o arquivo para leitura
conteudo = arquivo.read() #le o conteúdo do arquivo e armazena na variável conteudo
print(conteudo) #exibe o conteúdo do arquivo
arquivo.close() #fecha o arquivo


#aplicando o comando
with open("dados.txt", "r") as arquivo: 
    conteudo = arquivo.read() 
    print(conteudo)

    #arquivo com multiplas escritas
with open("nomes.txt", "w") as arquivo:
    arquivo.write("Alice\n")
    arquivo.write("Bob\n")
    arquivo.write("Charlie\n")


#lendo linha a linha)


with open("nomes.txt", "r") as arquivo:
    for linha in arquivo:
        print(linha)

        frutas = ['maçã', 'banana', 'laranja', 'uva', 'abacaxi']

with open("frutas.txt", "w") as arquivo:
    for f in frutas:
        arquivo.write(f + "\n")


        
        
#converter o arquivo em uma lista


with open("frutas.txt", "r") as arquivo:
    linhas = arquivo.readlines() #lê todas as linhas do arquivo e armazena em uma lista
    print(type(linhas))
    print(linhas) #exibe a lista de linhas


    #saida:['maçã', 'banana', 'laranja', 'uva', 'abacaxi']


with open("frutas.txt", "r") as arquivo:
    for linha in arquivo:
        print(linha.strip())

while True:
    nome = input("Digite o seu nome: ").title()
    if nome.lower() == "sair":
        break

    with open("cadastro.txt", "a") as arquivo:
        arquivo.write(nome + "\n")

aguas_claras = ("desigualdade social")