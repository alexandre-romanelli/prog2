from datetime import date, datetime
from entidade.entidade import Entidade

class Pet(Entidade):
    def __init__(self, id=None, responsavel=None, nome=None, genero=None, especie=None, raca=None, nascimento=None):
        super().__init__()
        self.id = id
        self.responsavel = responsavel
        self.nome = nome
        self.genero = genero
        self.especie = especie
        self.raca = raca
        self.nascimento = nascimento

    def get_id(self):
        return self.id

    def set_id(self, id):
        self.id = id

    def get_responsavel(self):
        return self.responsavel

    def set_responsavel(self, responsavel):
        self.responsavel = responsavel

    def get_nome(self):
        return self.nome

    def set_nome(self, nome):
        self.nome = nome

    def get_genero(self):
        return self.genero

    def set_genero(self, genero):
        self.genero = genero

    def get_especie(self):
        return self.especie

    def set_especie(self, especie):
        self.especie = especie

    def get_raca(self):
        return self.raca

    def set_raca(self, raca):
        self.raca = raca

    def get_nascimento(self):
        return self.nascimento

    def set_nascimento(self, nascimento):
        self.nascimento = nascimento

    def get_idade(self):
        hoje = date.today()
        data_nascimento = datetime.strptime(self.nascimento, "%Y-%m-%d").date()
        return hoje.year - data_nascimento.year - ((hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day))

# if __name__ == "__main__":
#     pet = Pet(id=1, responsavel=None, nome="Rex", genero="M", especie=None, raca=None, nascimento="04/12/2020")
#     print(f"Nome: {pet.get_nome()}, Idade: {pet.get_idade()} anos")