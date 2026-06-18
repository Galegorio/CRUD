usuarios = []

def criar():
    nome = input("Nome: ")
    idade = input("Idade: ")

    usuario = {
        "id": len(usuarios) + 1,
        "nome": nome,
        "idade": idade
    }

    usuarios.append(usuario)
    print("Usuário cadastrado com sucesso!")

def listar():
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    print("\n=== USUÁRIOS ===")
    for usuario in usuarios:
        print(
            f"ID: {usuario['id']} | "
            f"Nome: {usuario['nome']} | "
            f"Idade: {usuario['idade']}"
        )

def atualizar():
    id_usuario = int(input("Digite o ID do usuário: "))

    for usuario in usuarios:
        if usuario["id"] == id_usuario:
            usuario["nome"] = input("Novo nome: ")
            usuario["idade"] = input("Nova idade: ")
            print("Usuário atualizado!")
            return

    print("Usuário não encontrado.")

def deletar():
    id_usuario = int(input("Digite o ID do usuário: "))

    for usuario in usuarios:
        if usuario["id"] == id_usuario:
            usuarios.remove(usuario)
            print("Usuário removido!")
            return

    print("Usuário não encontrado.")

while True:
    print("\n=== MENU CRUD ===")
    print("1 - Criar")
    print("2 - Listar")
    print("3 - Atualizar")
    print("4 - Deletar")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        criar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        atualizar()
    elif opcao == "4":
        deletar()
    elif opcao == "5":
        print("Encerrando...")
        break
    else:
        print("Opção inválida!")