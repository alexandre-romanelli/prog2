from entidade.entidade import Entidade

class Especie(Entidade):
  def __init__(self, id, nome):
    self.id = id
    self.nome = nome

  def get_id(self):
    return self.id

  def set_id(self, id):
    self.id = id

  def get_nome(self):
    return self.nome

  def set_nome(self, nome):
    self.nome = nome
