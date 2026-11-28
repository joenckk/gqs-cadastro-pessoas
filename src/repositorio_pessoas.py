"""Contrato para os repositorios de pessoas."""

from abc import ABC, abstractmethod


class RepositorioPessoas(ABC):
    """Define as operacoes de armazenamento."""

    @abstractmethod
    def adicionar(self, pessoa):
        """Armazena uma pessoa."""

    @abstractmethod
    def buscar(self, nome):
        """Busca uma pessoa pelo nome."""

    @abstractmethod
    def atualizar(self, nome, pessoa):
        """Atualiza uma pessoa existente."""

    @abstractmethod
    def listar(self):
        """Retorna todas as pessoas."""
