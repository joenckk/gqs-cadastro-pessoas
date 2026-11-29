"""Testes das transacoes do repositorio MySQL."""

# pylint: disable=protected-access

from unittest.mock import MagicMock, patch

import mysql.connector
import pytest

from src.repositorio_pessoas_mysql import RepositorioPessoasMySQL


def test_commit_transacao():
    """Confirma a transacao quando a operacao funciona."""
    repositorio = RepositorioPessoasMySQL.__new__(
        RepositorioPessoasMySQL
    )
    conexao = MagicMock()
    conexao.__enter__.return_value = conexao
    cursor = conexao.cursor.return_value.__enter__.return_value
    cursor.rowcount = 1

    with patch.object(repositorio, "_conectar", return_value=conexao):
        resultado = repositorio._executar("SELECT 1", ())

    assert resultado == 1
    conexao.commit.assert_called_once()
    conexao.rollback.assert_not_called()


def test_rollback_transacao():
    """Desfaz a transacao quando ocorre um erro SQL."""
    repositorio = RepositorioPessoasMySQL.__new__(
        RepositorioPessoasMySQL
    )
    conexao = MagicMock()
    conexao.__enter__.return_value = conexao
    cursor = conexao.cursor.return_value.__enter__.return_value
    cursor.execute.side_effect = mysql.connector.Error("Erro simulado")

    with patch.object(repositorio, "_conectar", return_value=conexao):
        with pytest.raises(mysql.connector.Error):
            repositorio._executar("SQL INVALIDO", ())

    conexao.rollback.assert_called_once()
    conexao.commit.assert_not_called()
