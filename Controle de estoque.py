estoque = []

while True:
    print("\n" + "="*30)
    print("(1) Controle de estoque")
    print("(2) Registrar produto")
    print("(3) Buscar produto")
    print("(4) remover produtos")
    print("(5) Sair")
    print("="*30)

    menu = int(input("Pressione a opção desejada 1, 2 ou 3 "))

    if menu == 1:
        print("Acessando o controle de estoque...")

        print("\n--- EXIBINDO ESTOQUE ATUAL ---")

        if not estoque:
            print("O estoque está vazio! Cadastre algo na opção 2.")
        else:
            for produto in estoque:
                print(f"Produto: {produto['nome']} | Qtd: {produto['quantidade']} | Preço: R${produto['preco']:.2f}")

    elif menu == 2:
        print("========== CADASTRO DE PRODUTOS ==========")

        print("Acessando o controle de produto...")
        nome = str(input("Informe o nome do produto: "))
        quantidade = int(input("Informe a quantidade do produto: "))
        valor = float(input("Informe o valor do produto: "))

        novo_produto = {
            "nome": nome,
            "quantidade": quantidade,
            "preco": valor
        }

        estoque.append(novo_produto)
        print(f"\n{nome} adicionado ao sistema!")

        print(f"\nProduto {nome} cadastrado com sucesso!")
        print(f"Total em estoque: {quantidade} unidades.")

    elif menu == 3:
        buscar = str(input("Digite o nome do produto que deseja buscar "))

        encontrado_produto = False
        for produto in estoque:
            if produto['nome'].lower() == buscar.lower():

                print("\n===== PRODUTO ENCONTRADO =====")
                print(f"Produto: {produto['nome']}")
                print(f"Quantidade: {produto['quantidade']}")
                print(f"Preço: R${produto['preco']:.2f}")

                encontrado_produto = True

                if not(encontrado_produto):
                    print("produto não encontrado!")

    elif menu == 4:

        remover = input("Digite o nome do produto que deseja remover: ")
        for produto in estoque:
            if produto['nome'].lower() == remover.lower():
                estoque.remove(produto)
                print("\n===== PRODUTO REMOVADO =====")
                break
            else:
                print("Produto não encontrado")

    elif menu == 5:
        print("saindo do sistema...")
        break
    else:
        print("Opção invalida!")