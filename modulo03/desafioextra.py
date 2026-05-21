while True:
    # Exibindo o menu
    print("\n--- MENU DE OPERAÇÕES ---")
    print("1. Soma")
    print("2. Subtração")
    print("3. Sair")
    
    opcao = input("Escolha uma opção (1/2/3): ")
    
    # Verificando a opção escolhida
    if opcao == "3":
        print("Saindo do programa... Até logo!")
        break # Interrompe o laço while
        
    elif opcao == "1" or opcao == "2":
        # Pede os números apenas se a opção for válida
        v1 = float(input("Digite o primeiro número: "))
        v2 = float(input("Digite o segundo número: "))
        
        if opcao == "1":
            print(f"Resultado da Soma: {v1 + v2}")
        elif opcao == "2":
            print(f"Resultado da Subtração: {v1 - v2}")
            
    else:
        print("Opção inválida! Tente novamente.")