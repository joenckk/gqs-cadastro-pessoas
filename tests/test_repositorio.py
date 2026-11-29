
"""Testes do repositorio de pessoas."""

from src.cadastro import CadastroPessoas
from src.pessoa import Pessoa
from src.repositorio_pessoas_memoria import RepositorioPessoasMemoria


def test_adicionar_pessoa():
    """Verifica o armazenamento de uma pessoa."""
    repositorio = RepositorioPessoasMemoria()
    pessoa = Pessoa("Ana", 22, "ana@email.com")

    repositorio.adicionar(pessoa)

    assert repositorio.buscar("Ana") == pessoa


def test_atualizar_pessoa():
    """Verifica a atualizacao no repositorio."""
    repositorio = RepositorioPessoasMemoria()
    repositorio.adicionar(Pessoa("Ana", 22, "ana@email.com"))

    pessoa = Pessoa("Ana Silva", 23, "ana@email.com")

    assert repositorio.atualizar("Ana", pessoa) is True
    assert repositorio.buscar("Ana Silva") == pessoa


def test_atualizar_inexistente():
    """Verifica a atualizacao de uma pessoa inexistente."""
    repositorio = RepositorioPessoasMemoria()
    pessoa = Pessoa("Ana", 22, "ana@email.com")

    assert repositorio.atualizar("Pedro", pessoa) is False


def test_listar_repositorio():
    """Verifica a listagem do repositorio."""
    repositorio = RepositorioPessoasMemoria()
    repositorio.adicionar(Pessoa("Ana", 22, "ana@email.com"))
    repositorio.adicionar(Pessoa("Pedro", 20, "pedro@email.com"))

    assert len(repositorio.listar()) == 2


def test_repositorio_compartilhado():
    """Verifica o uso de um repositorio compartilhado."""
    repositorio = RepositorioPessoasMemoria()

    cadastro1 = CadastroPessoas(repositorio)
    cadastro2 = CadastroPessoas(repositorio)

    cadastro1.cadastrar("Ana", 22, "ana@email.com")

    assert cadastro2.buscar("Ana") is not None
