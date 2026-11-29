"""Testes unitarios da entidade Pessoa."""

import pytest

from src.pessoa import Pessoa


def test_dados_pessoa():
    """Verifica os atributos da pessoa."""
    pessoa = Pessoa("Ana", 23, "ana@email.com")
    assert pessoa.nome == "Ana"
    assert pessoa.idade == 23
    assert pessoa.email == "ana@email.com"


def test_remover_espacos():
    """Verifica a normalizacao dos dados."""
    pessoa = Pessoa(" Ana ", 23, " ana@email.com ")
    assert pessoa.nome == "Ana"
    assert pessoa.email == "ana@email.com"


def test_idade_zero():
    """Verifica a menor idade valida."""
    pessoa = Pessoa("Ana", 0, "ana@email.com")
    assert pessoa.idade == 0


@pytest.mark.parametrize("idade", [-1, -10, -100])
def test_idade_negativa(idade):
    """Rejeita idades negativas."""
    with pytest.raises(ValueError):
        Pessoa("Ana", idade, "ana@email.com")


@pytest.mark.parametrize("nome", ["", "   "])
def test_nome_vazio(nome):
    """Rejeita nomes vazios."""
    with pytest.raises(ValueError):
        Pessoa(nome, 23, "ana@email.com")


@pytest.mark.parametrize("email", ["", "   "])
def test_email_vazio(email):
    """Rejeita e-mails vazios."""
    with pytest.raises(ValueError):
        Pessoa("Ana", 23, email)


def test_alterar_idade():
    """Verifica a alteracao direta da idade."""
    pessoa = Pessoa("Ana", 20, "ana@email.com")
    pessoa.idade = 21
    assert pessoa.idade == 21
