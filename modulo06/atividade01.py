nome_arquivo = "diario.txt"

# 1. Gravando informações no arquivo
with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
    arquivo.write("Primeira linha do meu arquivo de texto.\n")
    arquivo.write("A manipulação de arquivos em Python é bem simples!\n")
    arquivo.write("Fim do arquivo.")
print(f"Arquivo '{nome_arquivo}' criado e escrito com sucesso!")

print("-" * 30)

# 2. Lendo informações a partir do arquivo
print("Lendo o conteúdo do arquivo:")
with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)