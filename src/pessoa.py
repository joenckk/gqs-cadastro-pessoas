
"""Representacao de uma pessoa cadastrada."""

from dataclasses import dataclass


@dataclass
class Pessoa:
    """Armazena os dados de uma pessoa."""

    nome: str
    idade: int
    email: str

    def __post_init__(self):
        """Valida os dados da pessoa."""
        self.nome = self.nome.strip()
        self.email = self.email.strip()

        if not self.nome:
            raise ValueError("Nome obrigatorio.")

        if self.idade < 0:
            raise ValueError("Idade invalida.")

        if not self.email:
            raise ValueError("E-mail obrigatorio.")

    def avaliar(self):
        """Classifica a pessoa de acordo com sua idade."""
        if self.idade >= 18:
            return "Maior de idade"
        return "Menor de idade"
