# Sistema de Controle de Estoque

from datetime import datetime

# Base de dados simples (em memória)
estoque = {}

# Função para cadastrar produto
def cadastrar_produto():
    nome = input("Digite o nome do produto: ").lower()

    if nome in estoque:
        print("Produto já cadastrado!")
    else:
        responsavel = input("Responsável pelo cadastro: ")    
    
        estoque[nome] = {"quantidade": 0, "responsavel": responsavel}
        print("Produto cadastrado com sucesso!")

# Entrada de produtos
def entrada_produto():
    nome = input("Produto: ").lower()

    if nome not in estoque:
        print("Produto não encontrado!")
        return

    quantidade = int(input("Quantidade recebida: "))
    data = datetime.now()

    estoque[nome]["quantidade"] += quantidade

    print(f"Entrada registrada em {data}")
    print(f"Estoque atual de {nome}: {estoque[nome]}")

# Saída de produtos
def saida_produto():
    nome = input("Produto: ").lower()

    if nome not in estoque:
        print("Produto não encontrado!")
        return

    quantidade = int(input("Quantidade retirada: "))

    if quantidade > estoque[nome]["quantidade"]:
        print("Estoque insuficiente!")
        return

    responsavel = input("Responsável pela saída: ")

    estoque[nome]["quantidade"] -= quantidade

    print(f"Saída registrada por {responsavel}")
    print(f"Estoque atual de {nome}: {estoque[nome]['quantidade']}")

    

# Menu principal
def menu():
    while True:
        print("\n--- SISTEMA DE ESTOQUE ---")
        print("1 - Cadastrar produto")
        print("2 - Entrada de produto")
        print("3 - Saída de produto")
        print("4 - Ver estoque")
        print("0 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            entrada_produto()
        elif opcao == "3":
            saida_produto()
        #elif opcao == "4":
            #print(estoque)

        elif opcao == "4":
            print("\n--- ESTOQUE COMPLETO ---")

            if not estoque:
                print("Nenhum produto cadastrado.")
            else:
                for produto, dados in estoque.items():
                    print(f"Produto: {produto}")
                    print(f"Quantidade: {dados['quantidade']}")
                    print(f"Responsável cadastro: {dados['responsavel']}")
                    print("---------------------------")
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida!")

# Executa o sistema
menu()