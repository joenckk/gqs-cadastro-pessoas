
"""Gerenciamento do cadastro de pessoas."""

from src.pessoa import Pessoa
from src.repositorio_pessoas_memoria import RepositorioPessoasMemoria


class CadastroPessoas:
    """Gerencia as operacoes de cadastro."""

    def __init__(self, repositorio=None):
        self._repositorio = (
            repositorio
            if repositorio is not None
            else RepositorioPessoasMemoria()
        )

    def cadastrar(self, nome, idade, email):
        """Cadastra uma nova pessoa."""
        pessoa = Pessoa(nome, idade, email)
        self._repositorio.adicionar(pessoa)
        return pessoa

    def buscar(self, nome):
        """Busca uma pessoa pelo nome."""
        return self._repositorio.buscar(nome)

    def alterar(self, nome, novo_nome, idade, email):
        """Altera os dados de uma pessoa existente."""
        if self.buscar(nome) is None:
            return False

        pessoa = Pessoa(novo_nome, idade, email)
        return self._repositorio.atualizar(nome, pessoa)

    def listar(self):
        """Retorna as pessoas cadastradas."""
        return self._repositorio.listar()
