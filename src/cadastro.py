
"""Gerenciamento do cadastro de pessoas."""

from src.pessoa import Pessoa


class CadastroPessoas:
    """Gerencia as operacoes de cadastro."""

    def __init__(self):
        self._pessoas = []

    def cadastrar(self, nome, idade, email):
        """Cadastra uma nova pessoa."""
        pessoa = Pessoa(nome, idade, email)
        self._pessoas.append(pessoa)
        return pessoa

    def buscar(self, nome):
        """Busca uma pessoa pelo nome."""
        for pessoa in self._pessoas:
            if pessoa.nome.lower() == nome.strip().lower():
                return pessoa
        return None

    def alterar(self, nome, novo_nome, idade, email):
        """Altera os dados de uma pessoa existente."""
        pessoa = self.buscar(nome)

        if pessoa is None:
            return False

        novos_dados = Pessoa(novo_nome, idade, email)

        pessoa.nome = novos_dados.nome
        pessoa.idade = novos_dados.idade
        pessoa.email = novos_dados.email

        return True

    def listar(self):
        """Retorna as pessoas cadastradas."""
        return self._pessoas.copy()
