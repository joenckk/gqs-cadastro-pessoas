
"""Testes automatizados do sistema de cadastro."""

import pytest

from src.cadastro import CadastroPessoas


def test_cadastrar_pessoa():
    """Verifica o cadastro de uma pessoa."""
    cadastro = CadastroPessoas()
    pessoa = cadastro.cadastrar("Ana", 22, "ana@email.com")

    assert pessoa.nome == "Ana"
    assert pessoa.idade == 22
    assert pessoa.email == "ana@email.com"
    assert len(cadastro.listar()) == 1


def test_buscar_pessoa():
    """Verifica a busca pelo nome."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 22, "ana@email.com")

    pessoa = cadastro.buscar("ana")

    assert pessoa is not None
    assert pessoa.nome == "Ana"


def test_buscar_pessoa_inexistente():
    """Verifica a busca por uma pessoa inexistente."""
    cadastro = CadastroPessoas()

    assert cadastro.buscar("Pedro") is None


def test_alterar_pessoa():
    """Verifica a alteracao dos dados."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 22, "ana@email.com")

    resultado = cadastro.alterar(
        "Ana", "Ana Silva", 23, "ana@email.com"
    )

    assert resultado is True
    assert cadastro.buscar("Ana Silva").idade == 23


def test_alterar_pessoa_inexistente():
    """Verifica uma alteracao inexistente."""
    cadastro = CadastroPessoas()

    assert cadastro.alterar(
        "Pedro", "Pedro Silva", 20, "pedro@email.com"
    ) is False


def test_listar_pessoas():
    """Verifica a listagem de pessoas."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 22, "ana@email.com")
    cadastro.cadastrar("Pedro", 15, "pedro@email.com")

    assert len(cadastro.listar()) == 2


def test_idade_invalida():
    """Verifica a rejeicao de idade negativa."""
    cadastro = CadastroPessoas()

    with pytest.raises(ValueError):
        cadastro.cadastrar("Ana", -1, "ana@email.com")


def test_nome_invalido():
    """Verifica a rejeicao de nome vazio."""
    cadastro = CadastroPessoas()

    with pytest.raises(ValueError):
        cadastro.cadastrar("", 22, "ana@email.com")


def test_email_invalido():
    """Verifica a rejeicao de e-mail vazio."""
    cadastro = CadastroPessoas()

    with pytest.raises(ValueError):
        cadastro.cadastrar("Ana", 22, "")


def test_maior_de_idade():
    """Verifica a classificacao de maioridade."""
    cadastro = CadastroPessoas()
    pessoa = cadastro.cadastrar("Ana", 18, "ana@email.com")

    assert pessoa.avaliar() == "Maior de idade"


def test_menor_de_idade():
    """Verifica a classificacao de menoridade."""
    cadastro = CadastroPessoas()
    pessoa = cadastro.cadastrar("Pedro", 17, "pedro@email.com")

    assert pessoa.avaliar() == "Menor de idade"
