"""Repositorio de pessoas em memoria."""

from src.repositorio_pessoas import RepositorioPessoas


class RepositorioPessoasMemoria(RepositorioPessoas):
    """Implementa o armazenamento em memoria."""

    def __init__(self):
        self._pessoas = []

    def adicionar(self, pessoa):
        """Adiciona uma pessoa."""
        self._pessoas.append(pessoa)

    def buscar(self, nome):
        """Busca uma pessoa pelo nome."""
        for pessoa in self._pessoas:
            if pessoa.nome.lower() == nome.strip().lower():
                return pessoa
        return None

    def atualizar(self, nome, pessoa):
        """Atualiza uma pessoa cadastrada."""
        for indice, atual in enumerate(self._pessoas):
            if atual.nome.lower() == nome.strip().lower():
                self._pessoas[indice] = pessoa
                return True
        return False

    def listar(self):
        """Retorna uma copia da lista de pessoas."""
        return self._pessoas.copy()
