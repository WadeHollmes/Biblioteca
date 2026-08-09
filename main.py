import fun
livros = {} # Dicionário para armazenar os dados do livro
livro =  {}  # Dicionário para armazenar os dados do livro

fun.inicio()
while True:
    try:
        opcao = input("Digite a opção desejada: ")
        if opcao == "1":
            fun.cadastrar_livro(livros, livro)
            print(livros.items())
        elif opcao == "2":
            fun.listar_livros(livros)
        elif opcao == "3":
            fun.consultar_livro(livros)
        elif opcao == "4":
            fun.atualizar_livro(livros)
        elif opcao == "5":
            fun.excluir_livro(livros)
        else:
            print("Opção inválida. Por favor, escolha uma opção entre 1 e 5.")
    except ValueError:
        print("Entrada inválida. Por favor, digite um número correspondente à opção desejada.")
    except KeyboardInterrupt:
        print("\nSaindo do programa. Até logo!")
        break
