"""Gerencia o cadastro de pessoas."""

from pessoa import Pessoa


class CadastroPessoas:
    """Mantém e gerencia as pessoas cadastradas."""

    def __init__(self):
        """Inicializa uma lista vazia de pessoas."""
        self.__pessoas = []

    def cadastrar(self, nome, idade, email):
        """Cadastra uma pessoa e retorna o objeto criado."""
        pessoa = Pessoa(nome, idade, email)
        self.__pessoas.append(pessoa)
        return pessoa

    def buscar_por_nome(self, nome):
        """Busca uma pessoa pelo nome e retorna None se não encontrar."""
        for pessoa in self.__pessoas:
            if pessoa.get_nome() == nome:
                return pessoa
        return None

    def listar(self):
        """Retorna a lista de pessoas cadastradas."""
        return self.__pessoas

    def alterar(self, nome, novo_nome, nova_idade, novo_email):
        """Altera os dados de uma pessoa encontrada pelo nome."""
        pessoa = self.buscar_por_nome(nome)
        if pessoa is None:
            return None
        pessoa.set_nome(novo_nome)
        pessoa.set_idade(nova_idade)
        pessoa.set_email(novo_email)
        return pessoa
