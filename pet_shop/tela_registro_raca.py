from CTkMessagebox import CTkMessagebox
import customtkinter as ctk

from dao.especie_dao import EspecieDao
from dao.raca_dao import RacaDao
from entidade.especie import Especie
from entidade.raca import Raca
from typing import List

class Tela_Registro_Raca(ctk.CTkToplevel):
  def __init__(self, master, registro):
    super().__init__(master)
    self.master = master
    self.registro = registro
    self.title("Registro de Raça")
    self.geometry("375x155")
    self.resizable(False, False)

    ctk.CTkLabel(master=self, text="Espécie:").grid(row=0, column=0, pady=10, stick="w", padx=10)
    self.especie_var = ctk.StringVar(master=self)
    self.option_menu_especie = ctk.CTkOptionMenu(master=self, values=[], 
                                                 variable=self.especie_var, width=200)
    self.option_menu_especie.grid(row=0, column=1, pady=10, padx=10, sticky="w")

    ctk.CTkLabel(master=self, text="Nome da raça:").grid(row=1, column=0, pady=10, stick="w", padx=10)
    self.nome_var = ctk.StringVar(master=self)
    ctk.CTkEntry(master=self, textvariable=self.nome_var, width=250).grid(row=1, column=1, pady=10, padx=10, sticky="w")

    frame = ctk.CTkFrame(master=self)
    frame.grid(row=2, column=0, columnspan=2, pady=10, padx=10, sticky="ew")
    ctk.CTkButton(master=frame, text="Salvar", command=self.salvar_registro).grid(row=0, column=0, 
                                                                                  pady=10, padx=10, 
                                                                                  sticky="w")

    self.mostrar_registro(raca=registro)
    self.grab_set()

  def obter_especie_selecionada(self):
      ind_especie = -1
      for i in range(len(self.lista_especies)):
          if self.lista_especies[i].get_nome() == self.option_menu_especie.get():
              ind_especie = i
              break
      if ind_especie >= 0 and ind_especie < len(self.lista_especies):
          return self.lista_especies[ind_especie]
      return None

  def preencher_opcoes_especie(self, especie_selecionada):
      self.lista_especies = EspecieDao().listar()
      nomes_especies = [especie.get_nome() for especie in self.lista_especies]
      self.option_menu_especie.configure(values=nomes_especies)
      if especie_selecionada:
          self.option_menu_especie.set(especie_selecionada.get_nome())

  def mostrar_registro(self, raca: Raca):
      # Preencher os campos de entrada com os valores do registro
      self.preencher_opcoes_especie(raca.get_especie())
      self.especie_var.set(raca.get_especie().get_nome() if raca.get_especie() else "")
      self.nome_var.set(raca.get_nome())

  def salvar_registro(self):
      # Atualizar os atributos da raça com os valores dos campos de entrada
      especie = self.obter_especie_selecionada()
      if not especie:
          self.mbox = CTkMessagebox(title="Erro", message="Selecione uma espécie!")
          self.wait_window(self.mbox)
          return
      self.registro.set_especie(especie)
      self.registro.set_nome(self.nome_var.get())
      
      if self.registro.get_id() == -1:
          raca_dao = RacaDao()
          raca_dao.inserir(self.registro)
          self.mbox = CTkMessagebox(title="Inserir", message="Registro inserido com sucesso!")
      else:
          raca_dao = RacaDao()
          raca_dao.alterar(self.registro)
          self.mbox = CTkMessagebox(title="Alterar", message="Registro alterado com sucesso!")

      # Fechar a janela após salvar
      self.master.atualizar_tabela()
      self.wait_window(self.mbox)
      self.destroy()
