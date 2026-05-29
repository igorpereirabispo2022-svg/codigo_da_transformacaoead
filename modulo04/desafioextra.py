# Inicializando a agenda de contatos
agenda = {}

while True:
    print("\n--- AGENDA DE CONTATOS ---")
    print("1. Adicionar contato")
    print("2. Remover contato")
    print("3. Buscar contato")
    print("4. Listar todos os contatos")
    print("5. Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        nome = input("Digite o nome do contato: ").strip()
        telefone = input("Digite o telefone: ").strip()
        # Adiciona ou atualiza a chave com o valor informado
        agenda[nome] = telefone
        print(f"Contato '{nome}' salvo com sucesso!")
        
    elif opcao == "2":
        nome = input("Digite o nome do contato que deseja remover: ").strip()
        # .pop() remove a chave se ela existir, ou retorna None se não existir
        if agenda.pop(nome, None) is not None:
            print(f"Contato '{nome}' removido com sucesso!")
        else:
            print("Contato não encontrado.")
            
    elif opcao == "3":
        nome = input("Digite o nome do contato que deseja buscar: ").strip()
        if nome in agenda:
            print(f"➔ Telefone de {nome}: {agenda[nome]}")
        else:
            print("Contato não encontrado na agenda.")
            
    elif opcao == "4":
        print("\n--- Lista de Contatos ---")
        if not agenda:
            print("A agenda está vazia.")
        else:
            for nome, telefone in agenda.items():
                print(f"• {nome}: {telefone}")
                
    elif opcao == "5":
        print("Saindo da agenda... Até mais!")
        break
    else:
        print("Opção inválida! Tente novamente.")