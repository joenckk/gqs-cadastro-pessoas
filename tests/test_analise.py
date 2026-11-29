"""Testes das funcionalidades de analise do cadastro."""

import pytest

from src.cadastro import CadastroPessoas
from src.main import (
    analisar_faixa_etaria,
    analisar_contato,
    analisar_email,
    analisar_pessoa,
)


@pytest.mark.parametrize(
    "idade, esperado",
    [
        (0, "crianca"),
        (11, "crianca"),
        (12, "adolescente"),
        (17, "adolescente"),
        (18, "adulto"),
        (59, "adulto"),
        (60, "idoso"),
    ],
)
def test_faixa_etaria(idade, esperado, capsys):
    """Verifica as faixas etarias."""
    analisar_faixa_etaria(idade)
    assert esperado in capsys.readouterr().out


@pytest.mark.parametrize(
    "email, esperado",
    [
        ("teste@gmail.com", "Provedor: Gmail"),
        ("teste@outlook.com", "Provedor: Outlook"),
        ("teste@email.com", "Provedor: outro"),
        ("teste", "E-mail invalido"),
    ],
)
def test_provedor_email(email, esperado, capsys):
    """Verifica a identificacao do provedor."""
    analisar_email(email)
    assert esperado in capsys.readouterr().out


@pytest.mark.parametrize(
    "idade, email, esperado",
    [
        (18, "teste@email.com", "Contato: completo"),
        (18, "teste", "Contato: e-mail invalido"),
        (17, "teste@email.com", "Contato: menor de idade"),
    ],
)
def test_contato(idade, email, esperado, capsys):
    """Verifica as informacoes de contato."""
    analisar_contato(idade, email)
    assert esperado in capsys.readouterr().out


def test_analisar_pessoa(monkeypatch, capsys):
    """Verifica a analise de uma pessoa cadastrada."""
    cadastro = CadastroPessoas()
    cadastro.cadastrar("Ana", 23, "ana@gmail.com")
    monkeypatch.setattr("builtins.input", lambda _: "Ana")

    analisar_pessoa(cadastro)

    resultado = capsys.readouterr().out
    assert "Faixa etaria: adulto" in resultado
    assert "Provedor: Gmail" in resultado
    assert "Contato: completo" in resultado


def test_analisar_pessoa_inexistente(monkeypatch, capsys):
    """Verifica a analise de uma pessoa inexistente."""
    cadastro = CadastroPessoas()
    monkeypatch.setattr("builtins.input", lambda _: "Ana")

    analisar_pessoa(cadastro)

    assert "Pessoa nao encontrada" in capsys.readouterr().out
