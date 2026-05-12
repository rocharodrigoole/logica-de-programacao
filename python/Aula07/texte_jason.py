# Criar Arquivo Usando Jason:
arquivo = open("dados.txt", "w") # Abrir arquivo txt com o nome requisitado.
arquivo.write("Olá, bem vindo ao mundo Python!") # Escrever conteudo no arquivo criado
arquivo.close() # fecha o arquivo para garantir que os dados sejam salvos corretamente

# Ler Arquivo
arquivo = open("dados.txt", "r")
conteudo = arquivo.read()
print(conteudo)
arquivo.close() 