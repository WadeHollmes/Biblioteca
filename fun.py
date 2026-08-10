def inicio(): # Função para exibir a mensagem de boas-vindas e as opções do menu
    bem_vindo = "Bem-vindo à biblioteca!"
    cont = len(bem_vindo)
    print("=" * cont)
    print(bem_vindo)
    print("=" * cont)
    mensagem = "Aqui você pode cadastrar, consultar, atualizar e excluir livros da biblioteca." 
    cont = len(mensagem)
    print(mensagem)
    print("=" * cont)
    print("O que deseja fazer?")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Consultar livro")
    print("4 - Atualizar livro")
    excluir = "5 - Excluir livro"
    print(excluir)
    cont = len(excluir)
    print("=" * cont)
    saida = "Caso queira sair, use Cltrl + C"
    cont = len(saida)
    print(saida)
    print("=" * cont)

def cadastrar_livro(livros, livro): # Função para cadastrar um livro no dicionário de livros
    while True: # Loop para garantir que o título do livro seja único
        titulo = input("Digite o título do livro: ").capitalize() # Armazena o título do livro com a primeira letra maiúscula
        if not livros.strip():
            print("O campo não pode ficar vazio!")
        elif titulo in livros:
            print("Livro já cadastrado. Por favor, escolha outro título.")
        else:
            break
    
        print("Livro já cadastrado. Por favor, escolha outro título.")
    livro['Titulo'] = titulo
    livro['Autor'] = input("Digite o autor do livro (enter para pular): ").capitalize() # Armazena o autor do livro com a primeira letra maiúscula
    while True: # Loop para garantir que o ano de publicação seja um número inteiro
        try:
            ano = int(input("Digite o ano de publicação do livro: "))
            livro['Ano'] = ano
            break
        except ValueError:
            print("Digite um numero inteiro!")
        except:
            print("Algo de errado, tente novamente")
    livros[titulo] = livro.copy() # Adiciona o livro ao dicionário de livros
    
    # saida de confirmação do cadastro do livro
    print("Livro cadastrado com sucesso!")
    # exibir os detalhes do livro cadastrado
    print(f"Detalhes do livro cadastrado: Titulo: {livro['Titulo']}, Autor: {livro['Autor']}, Ano: {livro['Ano']}")
    #listar_livros(livros) # Chama a função para listar os livros cadastrados  


    # limpeza do dicionário de livro para o próximo cadastro
    livro.clear()

def listar_livros(livros):
    if not livros:
        print("Nenhum livro cadastrado.")
        return
    print("Lista de livros cadastrados:")
    for titulo, livro in reversed(livros.items()):
        print(f"Titulo: {livro['Titulo']}, Autor: {livro['Autor']}, Ano: {livro['Ano']}")

def atualizar_livro(livros):
    if not livros:
        print("Nenhum livro cadastrado")
        return
    titulo = input("Digite o título do livro que deseja atualizar: ").capitalize()
    atualizar = livros[titulo].copy()
    del livros[titulo]
    while True:
        print("O que deseja atualizar?")
        print("1 - Título")
        print("2 - Autor")
        print("3 - Ano de publicação")
        print("4 - Sair da atualização")
        opcao = input("Digite a opção desejada: ")
        if opcao == "1":
            titulo = input("Digite o novo título do livro: ").capitalize()
            atualizar['Titulo'] = titulo
            livros[titulo] = atualizar.copy() # Adiciona o livro ao dicionário de livros
            
            print(f"Detalhes do livro cadastrado: Titulo: {atualizar['Titulo']}, Autor: {atualizar['Autor']}, Ano: {atualizar['Ano']}")
        elif opcao == "2":
            novo_autor = input("Digite o novo autor do livro: ").capitalize()
            atualizar['Autor'] = novo_autor
            livros[titulo] = atualizar.copy() # Adiciona o livro ao dicionário de livros

            print(f"Detalhes do livro cadastrado: Titulo: {atualizar['Titulo']}, Autor: {atualizar['Autor']}, Ano: {atualizar['Ano']}")
        elif opcao == "3":
            while True: # Loop para garantir que o ano de publicação seja um número inteiro
                    try:
                        ano = int(input("Digite o ano de publicação do livro: "))
                        atualizar['Ano'] = ano
                        break
                    except ValueError:
                        print("Digite um numero inteiro!")
                    except:
                        print("Algo de errado, tente novamente")
            livros[titulo] = atualizar.copy() # Adiciona o livro ao dicionário de livros
            print(f"Detalhes do livro cadastrado: Titulo: {atualizar['Titulo']}, Autor: {atualizar['Autor']}, Ano: {atualizar['Ano']}")
        elif opcao == "4":
            print("Saindo da atualização.")
            break

def excluir_livro(livros):
    if not livros:
        print("Nenhum livro cadastrado")
        return
    titulo = input("Digite o título do livro que deseja excluir: ").capitalize()
    if titulo in livros:
        del livros[titulo]
        print(f"Livro '{titulo}' excluído com sucesso.")
    else:
        print(f"Livro '{titulo}' não encontrado.")




while True: # Loop para garantir que o título do livro seja único
    try:
        titulo = input("Digite o título do livro: ").capitalize() # Armazena o título do livro com a primeira letra maiúscula
    if not titulo.strip():
        raise ValueError("O campo não pode ficar vazio!")
    if titulo in livros:
        raise ValueError("Livro já cadastrado. Por favor, escolha outro título.")
    break


