from CTkMessagebox import CTkMessagebox
import customtkinter as ctk
from typing import List

from dao.especie_dao import EspecieDao
from dao.pet_dao import PetDao
from dao.raca_dao import RacaDao
from dao.responsavel_dao import ResponsavelDao
from entidade.especie import Especie
from entidade.raca import Raca
from entidade.responsavel import Responsavel

class Tela_Registro_Pet(ctk.CTkToplevel):

  lista_responsaveis: List[Responsavel]
  lista_especies: List[Especie]
  lista_racas: List[Raca]

  def __init__(self, master, registro):
    super().__init__(master)
    self.master = master
    self.registro = registro
    self.title("Registro de Raça")
    self.geometry("365x338")
    self.resizable(False, False)

    ctk.CTkLabel(master=self, text="Responsável:").grid(row=0, column=0, pady=10, stick="w", padx=10)
    self.responsavel_var = ctk.StringVar(master=self)
    self.option_menu_responsavel = ctk.CTkOptionMenu(master=self, values=[], 
                                                    variable=self.responsavel_var, width=250)
    self.option_menu_responsavel.grid(row=0, column=1, pady=10, padx=10, sticky="w")

    ctk.CTkLabel(master=self, text="Nome do pet:").grid(row=1, column=0, pady=10, stick="w", padx=10)
    self.nome_var = ctk.StringVar(master=self)
    ctk.CTkEntry(master=self, textvariable=self.nome_var, width=250).grid(row=1, column=1, pady=10, padx=10, sticky="w")

    ctk.CTkLabel(master=self, text="Gênero:").grid(row=2, column=0, pady=10, stick="w", padx=10)
    self.genero_var = ctk.StringVar(master=self)
    self.option_menu_genero = ctk.CTkOptionMenu(master=self, values=["Macho", "Fêmea"], 
                                                variable=self.genero_var, width=200)
    self.option_menu_genero.grid(row=2, column=1, pady=10, padx=10, sticky="w")

    ctk.CTkLabel(master=self, text="Espécie:").grid(row=3, column=0, pady=10, stick="w", padx=10)
    self.especie_var = ctk.StringVar(master=self)
    self.option_menu_especie = ctk.CTkOptionMenu(master=self, values=[], 
                                                variable=self.especie_var, width=200)
    self.option_menu_especie.grid(row=3, column=1, pady=10, padx=10, sticky="w")

    ctk.CTkLabel(master=self, text="Raça:").grid(row=4, column=0, pady=10, stick="w", padx=10)
    self.raca_var = ctk.StringVar(master=self)
    self.option_menu_raca = ctk.CTkOptionMenu(master=self, values=[], 
                                             variable=self.raca_var, width=200)
    self.option_menu_raca.grid(row=4, column=1, pady=10, padx=10, sticky="w")

    ctk.CTkLabel(master=self, text="Nascimento:").grid(row=5, column=0, pady=10, stick="w", padx=10)
    self.nascimento_var = ctk.StringVar(master=self)
    ctk.CTkEntry(master=self, textvariable=self.nascimento_var, width=100).grid(row=5, column=1, pady=10, padx=10, sticky="w")

    frame = ctk.CTkFrame(master=self)
    frame.grid(row=6, column=0, columnspan=2, pady=10, padx=10, sticky="ew")
    ctk.CTkButton(master=frame, text="Salvar", command=self.salvar_registro).grid(row=0, column=0, 
                                                                                  pady=10, padx=10, 
                                                                                  sticky="w")

    self.carregar_opcoes_responsavel(responsavel_selecionado=registro.get_responsavel())
    self.carregar_opcoes_especie(especie_selecionada=registro.get_especie())
    self.carregar_opcoes_raca(raca_selecionada=registro.get_raca())
    self.mostrar_registro(self.registro)
    self.grab_set()

  def carregar_opcoes_responsavel(self, responsavel_selecionado):
      responsavel_dao = ResponsavelDao()
      self.lista_responsaveis = responsavel_dao.listar()
      nomes_responsaveis = [responsavel.get_nome() for responsavel in self.lista_responsaveis]
      self.option_menu_responsavel.configure(values=nomes_responsaveis)
      if responsavel_selecionado:
          self.option_menu_responsavel.set(responsavel_selecionado.get_nome())

  def carregar_opcoes_especie(self, especie_selecionada):
      especie_dao = EspecieDao()
      self.lista_especies = especie_dao.listar()
      nomes_especies = [especie.get_nome() for especie in self.lista_especies]
      self.option_menu_especie.configure(values=nomes_especies)
      if especie_selecionada:
          self.option_menu_especie.set(especie_selecionada.get_nome())

  def carregar_opcoes_raca(self, raca_selecionada):
      raca_dao = RacaDao()
      self.lista_racas = raca_dao.listar()
      nomes_racas = [raca.get_nome() for raca in self.lista_racas]
      self.option_menu_raca.configure(values=nomes_racas)
      if raca_selecionada:
          self.option_menu_raca.set(raca_selecionada.get_nome())

  def mostrar_registro(self, registro):
    # Preencher os campos de entrada com os valores do registro
    if registro.get_id() == -1:
        self.nome_var.set("")
        self.genero_var.set("Macho")
        self.responsavel_var.set("")
        self.especie_var.set("")
        self.raca_var.set("")
        self.nascimento_var.set("")
    else:
        self.nome_var.set(registro.get_nome())
        self.genero_var.set("Macho" if registro.get_genero() == "M" else "Fêmea")
        self.responsavel_var.set(registro.get_responsavel().get_nome())
        self.especie_var.set(registro.get_especie().get_nome())
        self.raca_var.set(registro.get_raca().get_nome())
        self.nascimento_var.set(registro.get_nascimento())

  def obter_responsavel_selecionado(self) -> Responsavel:
      ind_responsavel = -1
      for i in range(len(self.lista_responsaveis)):
          if self.lista_responsaveis[i].get_nome() == self.option_menu_responsavel.get():
              ind_responsavel = i
              break
      if ind_responsavel >= 0 and ind_responsavel < len(self.lista_responsaveis):
          return self.lista_responsaveis[ind_responsavel]
      return None

  def obter_especie_selecionada(self) -> Especie:
      ind_especie = -1
      for i in range(len(self.lista_especies)):
          if self.lista_especies[i].get_nome() == self.option_menu_especie.get():
              ind_especie = i
              break
      if ind_especie >= 0 and ind_especie < len(self.lista_especies):
          return self.lista_especies[ind_especie]
      return None

  def obter_raca_selecionada(self) -> Raca:
      ind_raca = -1
      for i in range(len(self.lista_racas)):
          if self.lista_racas[i].get_nome() == self.option_menu_raca.get():
              ind_raca = i
              break
      if ind_raca >= 0 and ind_raca < len(self.lista_racas):
          return self.lista_racas[ind_raca]
      return None

  def salvar_registro(self):
      # Atualizar os atributos do pet com os valores dos campos de entrada
      self.registro.set_nome(self.nome_var.get())
      self.registro.set_responsavel(self.obter_responsavel_selecionado())
      self.registro.set_genero(self.genero_var.get())
      self.registro.set_especie(self.obter_especie_selecionada())
      self.registro.set_raca(self.obter_raca_selecionada())
      self.registro.set_nascimento(self.nascimento_var.get())
      if self.registro.get_id() == -1:
        PetDao().inserir(self.registro)
        self.mbox = CTkMessagebox(master=self, title="Inserir", message="Registro inserido com sucesso!")
      else:
        PetDao().alterar(self.registro)
        self.mbox = CTkMessagebox(master=self, title="Alterar", message="Registro alterado com sucesso!")
      self.master.atualizar_tabela()
      self.wait_window(self.mbox)
      self.destroy()