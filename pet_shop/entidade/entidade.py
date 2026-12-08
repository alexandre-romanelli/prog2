from abc import ABC, abstractmethod

class Entidade(ABC):
  @abstractmethod
  def get_id(self) -> int:
    pass

  @abstractmethod
  def set_id(self, id: int):
    pass
