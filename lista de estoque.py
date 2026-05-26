# Sistema de Gestão de Estoque

# Estrutura de dados inicial
estoque = {}

# Laço principal
while True:
    print("\n=== MENU DE OPÇÕES ===")
    print("1 - Entrada de Produto")
    print("2 - Consulta de Estoque")
    print("3 - Saída de Produto")
    print("4 - Encerrar Sistema")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:  # Entrada de Produto
        nome = input("Digite o nome do produto: ")
        qtd = int(input("Digite a quantidade a adicionar: "))
        if nome in estoque:
            estoque[nome] += qtd
        else:
            estoque[nome] = qtd
        print(f"Produto {nome} atualizado. Estoque atual: {estoque[nome]}")

    elif opcao == 2:  # Consulta de Estoque
        nome = input("Digite o nome do produto: ")
        if nome in estoque:
            print(f"Estoque de {nome}: {estoque[nome]}")
        else:
            print("Produto não encontrado")

    elif opcao == 3:  # Saída de Produto
        nome = input("Digite o nome do produto: ")
        qtd = int(input("Digite a quantidade a retirar: "))
        if nome in estoque:
            if estoque[nome] >= qtd:
                estoque[nome] -= qtd
                print(f"Saída realizada com sucesso. Estoque atual de {nome}: {estoque[nome]}")
            else:
                print("Estoque insuficiente")
        else:
            print("Produto não encontrado")

    elif opcao == 4:  # Encerramento
        print("Encerrando o sistema... Obrigado por utilizar nosso programa!")
        break

    else:  # Opção inválida
        print("Opção inválida. Por favor, escolha uma opção válida do menu.")
