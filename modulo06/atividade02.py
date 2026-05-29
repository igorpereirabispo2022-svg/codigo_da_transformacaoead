import json

nome_arquivo_json = "clientes.json"

# Dicionário inicial de clientes
dados_clientes = {
    "cliente_1": {"nome": "Carlos Sousa", "email": "carlos@email.com", "ativo": True},
    "cliente_2": {"nome": "Beatriz Reis", "email": "beatriz@email.com", "ativo": False}
}

# 1. Salvando o dicionário no arquivo JSON
with open(nome_arquivo_json, "w", encoding="utf-8") as arquivo:
    # indent=4 serve para deixar o arquivo visualmente organizado (formatado)
    json.dump(dados_clientes, arquivo, indent=4, ensure_ascii=False)
print(f"Dados de clientes salvos em '{nome_arquivo_json}'.")

print("-" * 30)

# 2. Carregando e exibindo os dados do arquivo JSON
with open(nome_arquivo_json, "r", encoding="utf-8") as arquivo:
    dados_carregados = json.load(arquivo)

print("Dados recuperados do JSON:")
for chave, info in dados_carregados.items():
    print(f"ID: {chave} | Nome: {info['nome']} | Email: {info['email']}")