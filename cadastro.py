
"""Sistema de Cadastro de Pessoas."""

pessoas = []


def exibir_menu():
    """Exibe as opcoes disponiveis no sistema."""
    print("\n=========================")
    print(" CADASTRO DE PESSOAS")
    print("=========================")
    print("1 - Cadastrar pessoa")
    print("2 - Consultar pessoa")
    print("3 - Alterar pessoa")
    print("4 - Listar pessoas")
    print("5 - Sair")


def ler_dados():
    """Le e valida os dados informados pelo usuario."""
    nome = input("Nome: ").strip()

    try:
        idade = int(input("Idade: "))
    except ValueError:
        print("Idade invalida.")
        return None

    email = input("E-mail: ").strip()

    if not nome or idade < 0 or not email:
        print("Dados invalidos.")
        return None

    return {
        "nome": nome,
        "idade": idade,
        "email": email
    }


def avaliar_pessoa(pessoa):
    """Classifica a pessoa de acordo com sua idade."""
    if pessoa["idade"] >= 18:
        return "Maior de idade"
    return "Menor de idade"


def exibir_pessoa(pessoa):
    """Exibe os dados da pessoa cadastrada."""
    print("Nome:", pessoa["nome"])
    print("Idade:", pessoa["idade"])
    print("E-mail:", pessoa["email"])
    print("Situacao:", avaliar_pessoa(pessoa))


def cadastrar_pessoa():
    """Adiciona uma nova pessoa ao cadastro."""
    pessoa = ler_dados()

    if pessoa is not None:
        pessoas.append(pessoa)
        print("Pessoa cadastrada!")
        exibir_pessoa(pessoa)


def buscar_pessoa(nome):
    """Busca uma pessoa pelo nome informado."""
    for pessoa in pessoas:
        if pessoa["nome"].lower() == nome.lower():
            return pessoa

    return None


def consultar_pessoa():
    """Consulta e apresenta os dados de uma pessoa."""
    nome = input("Nome para consultar: ").strip()
    pessoa = buscar_pessoa(nome)

    if pessoa is None:
        print("Nao encontrado.")
    else:
        exibir_pessoa(pessoa)


def alterar_pessoa():
    """Atualiza os dados de uma pessoa cadastrada."""
    nome = input("Nome para alterar: ").strip()
    pessoa = buscar_pessoa(nome)

    if pessoa is None:
        print("Nao encontrado.")
        return

    print("Dados atuais:")
    exibir_pessoa(pessoa)

    print("Informe os novos dados:")
    novos_dados = ler_dados()

    if novos_dados is not None:
        pessoa.update(novos_dados)
        print("Pessoa alterada!")


def listar_pessoas():
    """Lista todas as pessoas cadastradas."""
    if not pessoas:
        print("Nenhuma pessoa cadastrada.")

    for pessoa in pessoas:
        exibir_pessoa(pessoa)
        print("-------------------------")

    print("Total:", len(pessoas))


def executar():
    """Controla a execucao do menu principal."""
    while True:
        exibir_menu()

        try:
            opcao = int(input("Escolha uma opcao: "))
        except ValueError:
            print("Digite uma opcao valida.")
            continue

        if opcao == 1:
            cadastrar_pessoa()
        elif opcao == 2:
            consultar_pessoa()
        elif opcao == 3:
            alterar_pessoa()
        elif opcao == 4:
            listar_pessoas()
        elif opcao == 5:
            print("Saindo...")
            break
        else:
            print("Opcao invalida.")

    print("Fim do programa")


if __name__ == "__main__":
    executar()
