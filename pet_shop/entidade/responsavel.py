
from entidade.entidade import Entidade


class Responsavel(Entidade):
    def __init__(self, id: int, nome: str, telefone: str, endereco: str):
        super().__init__()
        self.id = id
        self.nome = nome
        self.telefone = telefone
        self.endereco = endereco

    def get_id(self) -> int:
        return self.id

    def set_id(self, id: int):
        self.id = id

    def get_nome(self) -> str:
        return self.nome

    def set_nome(self, nome: str):
        self.nome = nome

    def get_telefone(self) -> str:
        return self.telefone

    def set_telefone(self, telefone: str):
        self.telefone = telefone

    def get_endereco(self) -> str:
        return self.endereco

    def set_endereco(self, endereco: str):
        self.endereco = endereco
