
"""Interface principal do sistema de cadastro."""

import os

from src.cadastro import CadastroPessoas
from src.repositorio_pessoas_memoria import RepositorioPessoasMemoria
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
    print("5 - Avaliar cadastro")
    print("6 - Sair")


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
        dados = ler_dados()
        if cadastro.alterar(nome, *dados):
            print("Pessoa alterada!")
            exibir_pessoa(cadastro.buscar(dados[0]))
        else:
            print("Nao foi possivel alterar a pessoa.")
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



def analisar_faixa_etaria(idade):
    """Analisa a faixa etaria."""
    if idade < 12:
        print("Faixa etaria: crianca")
    elif idade < 18:
        print("Faixa etaria: adolescente")
    elif idade < 60:
        print("Faixa etaria: adulto")
    else:
        print("Faixa etaria: idoso")


def analisar_contato(idade, email):
    """Analisa as informacoes de contato."""
    if idade >= 18 and "@" in email:
        print("Contato: completo")
    elif idade >= 18:
        print("Contato: e-mail invalido")
    else:
        print("Contato: menor de idade")


def analisar_email(email):
    """Analisa o provedor de e-mail."""
    if "@" not in email:
        print("E-mail invalido")
    elif email.endswith("@gmail.com"):
        print("Provedor: Gmail")
    elif email.endswith("@outlook.com"):
        print("Provedor: Outlook")
    else:
        print("Provedor: outro")


def analisar_pessoa(cadastro):
    """Analisa os dados de uma pessoa."""
    nome = input("Nome para analisar: ")
    pessoa = cadastro.buscar(nome)

    if pessoa is None:
        print("Pessoa nao encontrada")
    else:
        analisar_faixa_etaria(pessoa.idade)
        analisar_email(pessoa.email)
        analisar_contato(pessoa.idade, pessoa.email)


def criar_repositorio():
    """Seleciona a implementacao do repositorio."""
    if os.getenv("USAR_MYSQL", "1") == "1":
        return RepositorioPessoasMySQL()
    return RepositorioPessoasMemoria()

def executar():
    """Controla a execucao do sistema."""
    cadastro = CadastroPessoas(criar_repositorio())

    operacoes = {
        "1": cadastrar_pessoa,
        "2": consultar_pessoa,
        "3": alterar_pessoa,
        "4": listar_pessoas,
        "5": analisar_pessoa
    }

    while True:
        exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "6":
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
