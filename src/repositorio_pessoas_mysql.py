"""Repositorio de pessoas com persistencia em MySQL."""

import os

import mysql.connector

from src.pessoa import Pessoa
from src.repositorio_pessoas import RepositorioPessoas


class RepositorioPessoasMySQL(RepositorioPessoas):
    """Implementa o armazenamento de pessoas em MySQL."""

    def __init__(self):
        self._config = {
            "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
            "port": int(os.getenv("MYSQL_PORT", "3309")),
            "user": os.getenv("MYSQL_USER", "root"),
            "password": os.environ["MYSQL_PASSWORD"],
            "database": "cadastro_pessoas"
        }
        self._criar_tabela()

    def _conectar(self):
        """Abre uma conexao com o banco."""
        return mysql.connector.connect(**self._config)

    def _executar(self, sql, parametros=()):
        """Executa uma operacao de escrita."""
        with self._conectar() as conexao:
            try:
                with conexao.cursor() as cursor:
                    cursor.execute(sql, parametros)
                    conexao.commit()
                    return cursor.rowcount
            except mysql.connector.Error:
                conexao.rollback()
                raise

    def _consultar(self, sql, parametros=()):
        """Executa uma consulta ao banco."""
        with self._conectar() as conexao:
            with conexao.cursor() as cursor:
                cursor.execute(sql, parametros)
                return cursor.fetchall()

    def _criar_tabela(self):
        """Cria a tabela de pessoas quando necessario."""
        self._executar("""
            CREATE TABLE IF NOT EXISTS pessoas (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nome VARCHAR(150) NOT NULL,
                idade INT NOT NULL,
                email VARCHAR(255) NOT NULL
            )
        """)

    def adicionar(self, pessoa):
        """Insere uma pessoa no banco."""
        self._executar(
            "INSERT INTO pessoas (nome, idade, email) VALUES (%s, %s, %s)",
            (pessoa.nome, pessoa.idade, pessoa.email)
        )

    def buscar(self, nome):
        """Busca uma pessoa pelo nome."""
        registros = self._consultar(
            "SELECT nome, idade, email FROM pessoas "
            "WHERE LOWER(nome) = LOWER(%s) ORDER BY id LIMIT 1",
            (nome.strip(),)
        )

        if registros:
            return Pessoa(*registros[0])

        return None

    def atualizar(self, nome, pessoa):
        """Atualiza uma pessoa existente."""
        if self.buscar(nome) is None:
            return False

        self._executar(
            "UPDATE pessoas SET nome = %s, idade = %s, email = %s "
            "WHERE LOWER(nome) = LOWER(%s) ORDER BY id LIMIT 1",
            (pessoa.nome, pessoa.idade, pessoa.email, nome.strip())
        )

        return True

    def listar(self):
        """Retorna todas as pessoas cadastradas."""
        registros = self._consultar(
            "SELECT nome, idade, email FROM pessoas ORDER BY id"
        )

        return [Pessoa(*registro) for registro in registros]
