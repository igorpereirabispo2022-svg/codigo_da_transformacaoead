import csv

nome_arquivo_csv = "notas_alunos.csv"

# 1. Adicionando/Salvando notas no CSV
# O modo 'a' (append) adiciona novos dados ao final do arquivo sem apagar o que já existe
with open(nome_arquivo_csv, "a", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    
    # Se o arquivo estivesse vazio, poderíamos criar um cabeçalho aqui.
    # Vamos simular a gravação de três linhas de alunos diretamente:
    escritor.writerow(["Ana Clara", "8.5", "9.0"])
    escritor.writerow(["Bruno Lima", "6.0", "5.5"])
    escritor.writerow(["Clara Cruz", "10.0", "9.5"])

print(f"Notas adicionadas com sucesso em '{nome_arquivo_csv}'.")
print("-" * 30)

# 2. Carregando e exibindo as informações do CSV
print("Exibindo notas salvas na planilha:")
with open(nome_arquivo_csv, "r", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    
    for linha in leitor:
        # Cada linha do arquivo vira uma lista de strings
        if linha: # Evita linhas vazias
            print(f"Aluno: {linha[0]} | Nota 1: {linha[1]} | Nota 2: {linha[2]}")