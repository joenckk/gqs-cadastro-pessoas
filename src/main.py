
"""Interface principal do sistema de cadastro."""

from src.cadastro import CadastroPessoas
from src.repositorio_pessoas_mysql import RepositorioPessoasMySQL


def exibir_menu():
    """Exibe as opcoes do sistema."""
    print("\n=========================")
    print(" CADASTRO DE PESSOAS")
    print("=========================")
    print("1 - Cadastrar pessoa")
    print("2 - Consultar pessoa")
    print("3 - Alterar pessoa")
    print("4 - Listar pessoas")
    print("5 - Sair")


def ler_dados():
    """Le os dados informados pelo usuario."""
    nome = input("Nome: ").strip()
    idade = int(input("Idade: "))
    email = input("E-mail: ").strip()
    return nome, idade, email


def exibir_pessoa(pessoa):
    """Exibe os dados de uma pessoa."""
    print("Nome:", pessoa.nome)
    print("Idade:", pessoa.idade)
    print("E-mail:", pessoa.email)
    print("Situacao:", pessoa.avaliar())


def cadastrar_pessoa(cadastro):
    """Realiza o cadastro pela interface."""
    try:
        pessoa = cadastro.cadastrar(*ler_dados())
        print("Pessoa cadastrada!")
        exibir_pessoa(pessoa)
    except ValueError as erro:
        print("Dados invalidos:", erro)


def consultar_pessoa(cadastro):
    """Consulta uma pessoa cadastrada."""
    nome = input("Nome para consultar: ")
    pessoa = cadastro.buscar(nome)

    if pessoa is None:
        print("Nao encontrado.")
    else:
        exibir_pessoa(pessoa)


def alterar_pessoa(cadastro):
    """Altera uma pessoa cadastrada."""
    nome = input("Nome para alterar: ")
    pessoa = cadastro.buscar(nome)

    if pessoa is None:
        print("Nao encontrado.")
        return

    print("Dados atuais:")
    exibir_pessoa(pessoa)

    try:
        print("Informe os novos dados:")
        cadastro.alterar(nome, *ler_dados())
        print("Pessoa alterada!")
    except ValueError as erro:
        print("Dados invalidos:", erro)


def listar_pessoas(cadastro):
    """Lista as pessoas cadastradas."""
    pessoas = cadastro.listar()

    if not pessoas:
        print("Nenhuma pessoa cadastrada.")

    for pessoa in pessoas:
        exibir_pessoa(pessoa)
        print("-------------------------")

    print("Total:", len(pessoas))


def executar():
    """Controla a execucao do sistema."""
    cadastro = CadastroPessoas(RepositorioPessoasMySQL())

    operacoes = {
        "1": cadastrar_pessoa,
        "2": consultar_pessoa,
        "3": alterar_pessoa,
        "4": listar_pessoas
    }

    while True:
        exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "5":
            print("Saindo...")
            break

        operacao = operacoes.get(opcao)

        if operacao is None:
            print("Opcao invalida.")
        else:
            operacao(cadastro)

    print("Fim do programa")


if __name__ == "__main__":
    executar()
