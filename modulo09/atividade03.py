print("--- Validação de Cadastro ---")

while True:
    try:
        idade = int(input("Digite a sua idade: "))
        
        # Validando o critério de negócio (idade não pode ser negativa ou irreal)
        if idade < 0 or idade > 120:
            raise ValueError("A idade deve ser um número entre 0 e 120 anos.")
        
        # Se chegou aqui, a entrada é válida e saímos do loop
        break

    except ValueError as erro:
        # Mostra o erro nativo de conversão ou a mensagem personalizada do 'raise'
        if "invalid literal" in str(erro):
            print("❌ Erro: Por favor, digite um número inteiro válido (letras não são permitidas).")
        else:
            print(f"❌ Erro: {erro}")

print(f"✅ Idade cadastrada com sucesso: {idade} anos.")