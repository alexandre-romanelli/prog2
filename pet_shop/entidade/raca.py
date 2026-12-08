
from entidade.entidade import Entidade
from entidade.especie import Especie


class Raca(Entidade):
    def __init__(self, id: int, especie: Especie, nome: str):
        super().__init__()
        self.id = id
        self.nome = nome
        self.especie = especie

    def get_id(self) -> int:
        return self.id

    def set_id(self, id: int):
        self.id = id

    def get_nome(self) -> str:
        return self.nome

    def set_nome(self, nome: str):
        self.nome = nome

    def get_especie(self):
        return self.especie

    def set_especie(self, especie: str):
        self.especie = especie
