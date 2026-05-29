# Inicializando a lista de compras vazia
lista_compras = []

while True:
    print("\n--- LISTA DE COMPRAS ---")
    print(f"Itens atuais: {lista_compras if lista_compras else 'Lista vazia'}")
    print("1. Adicionar item")
    print("2. Remover item")
    print("3. Visualizar lista atualizada")
    print("4. Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        item = input("Digite o nome do item para adicionar: ").strip()
        if item:
            lista_compras.append(item)
            print(f"'{item}' adicionado com sucesso!")
            
    elif opcao == "2":
        item = input("Digite o nome do item para remover: ").strip()
        if item in lista_compras:
            lista_compras.remove(item)
            print(f"'{item}' removido com sucesso!")
        else:
            print("Esse item não está na lista.")
            
    elif opcao == "3":
        print("\n--- Sua Lista Atualizada ---")
        if not lista_compras:
            print("A lista está vazia.")
        else:
            for i, item in enumerate(lista_compras, start=1):
                print(f"{i}. {item}")
                
    elif opcao == "4":
        print("Saindo do gerenciador de compras. Até logo!")
        break
    else:
        print("Opção inválida! Tente novamente.")