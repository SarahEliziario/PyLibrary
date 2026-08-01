biblioteca = []


def cadastrar_livro():
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    categoria = input("Digite a categoria do livro: ")

    while True:
        disponivel = input("O livro está disponível? (Sim/Não): ").strip().capitalize()

        if disponivel == "Sim" or disponivel == "Não" or disponivel == "Nao":
            break

        print("Opção inválida. Por favor, digite 'Sim' ou 'Não'.")

    Livro = {
        "Título": titulo,
        "Autor": autor,
        "Categoria": categoria,
        "Disponível": disponivel
    }

    biblioteca.append(Livro)

    print("\nLivro cadastrado com sucesso!")


def listar_livros():
    print("\n===== LIVROS CADASTRADOS =====")

    if len(biblioteca) == 0:
        print("Nenhum livro cadastrado.")

    else:
        for livro in biblioteca:
            print(f"\nTítulo: {livro['Título']}")
            print(f"Autor: {livro['Autor']}")
            print(f"Categoria: {livro['Categoria']}")
            print(f"Disponível: {livro['Disponível']}")
            print("-----------------------------")


def buscar_livro():
    pesquisa = input("Digite o título do livro que deseja buscar: ")

    for livro in biblioteca:
        if livro["Título"].lower() == pesquisa.lower():
            print("\nLivro encontrado!")

            print(f"Título: {livro['Título']}")
            print(f"Autor: {livro['Autor']}")
            print(f"Categoria: {livro['Categoria']}")
            print(f"Disponível: {livro['Disponível']}")

            return

    print("\nLivro não encontrado.")


def remover_livro():
    pesquisa = input("Digite o título do livro que deseja remover: ")

    for livro in biblioteca:
        if livro["Título"].lower() == pesquisa.lower():
            biblioteca.remove(livro)

            print("\nLivro removido com sucesso!")

            return

    print("\nLivro não encontrado.")


def atualizar_livro():
    pesquisa = input("Digite o título do livro que deseja atualizar: ")

    for livro in biblioteca:

        if livro["Título"].lower() == pesquisa.lower():

            print("\nLivro encontrado!")

            novo_autor = input("Digite o novo autor: ")
            nova_categoria = input("Digite a nova categoria: ")

            while True:
                nova_disponibilidade = input("Está disponível? (Sim/Não): ").strip().capitalize()

                if nova_disponibilidade == "Sim" or nova_disponibilidade == "Não" or nova_disponibilidade == "Nao":
                    break

                print("Digite apenas Sim ou Não.")

            livro["Autor"] = novo_autor
            livro["Categoria"] = nova_categoria
            livro["Disponível"] = nova_disponibilidade

            print("\nLivro atualizado com sucesso!")

            return

    print("\nLivro não encontrado.")


while True:

    print("\n===== BEM-VINDOS À BIBLIOTECA =====")
    print("-----------------------------")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Remover livro")
    print("5 - Atualizar livro")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ")


    if opcao == "1":
        cadastrar_livro()

    elif opcao == "2":
        listar_livros()

    elif opcao == "3":
        buscar_livro()

    elif opcao == "4":
        remover_livro()

    elif opcao == "5":
        atualizar_livro()

    elif opcao == "6":
        print("Programa encerrado. Obrigado por utilizar a biblioteca!")
        break

    else:
        print("Opção inválida.")