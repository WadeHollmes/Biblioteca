def inicio():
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
    print("2 - Consultar livro")
    print("3 - Atualizar livro")
    excluir = "4 - Excluir livro"
    print(excluir)
    cont = len(excluir)
    print("=" * cont)
    saida = "Caso queira sair, use Cltrl + C"
    cont = len(saida)
    print(saida)
    print("=" * cont)

def cadastrar_livro(livros, livro):
    while True:
        titulo = input("Digite o título do livro: ")
        if titulo not in livros:
            break
        print("Livro já cadastrado. Por favor, escolha outro título.")
    livro['Titulo'] = titulo.capitalize()
    livro['Autor'] = input("Digite o autor do livro: ").capitalize()
    while True:
        try:
            ano = int(input("Digite o ano de publicação do livro: "))
            livro['Ano'] = ano
            break
        except ValueError:
            print("Digite um numero inteiro!")
        except:
            print("Algo de errado, tente novamente")
    titulo = titulo.upper()
    livros[titulo] = livro.copy()
    
    # saida de confirmação do cadastro do livro
    print("Livro cadastrado com sucesso!")
    print(f"Titulo: {livro['Titulo']}, Autor: {livro['Autor']}, Ano: {livro['Ano']}")

def consultar_livro(livros):
    if not livros:
        print("Nenhum livro cadastrado.")
        return
    titulo = input("Digite o título do livro que deseja consultar: ").upper()
    if titulo in livros:
        livro = livros[titulo]
        print(f"Titulo: {livro['titulo']}, Autor: {livro['autor']}, Ano: {livro['ano']}")
    else:        print("Livro não encontrado.")

def atualizar_livro(livros):
    if not livros:
        print("Nenhum livro cadastrado")