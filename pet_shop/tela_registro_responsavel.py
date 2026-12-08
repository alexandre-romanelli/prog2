import customtkinter as ctk

from dao.especie_dao import EspecieDao
from entidade.responsavel import Responsavel
from dao.responsavel_dao import ResponsavelDao
from CTkMessagebox import CTkMessagebox

class Tela_Registro_Responsavel(ctk.CTkToplevel):
  def __init__(self, master, responsavel: Responsavel):
    super().__init__()
    self.master = master
    self.responsavel = responsavel
    self.title("Registro de Responsável")
    self.geometry("300x250")

    # Criar campos de entrada para os atributos do responsável
    ctk.CTkLabel(master=self, text="Nome:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
    self.nome_var = ctk.StringVar(master=self, value=responsavel.get_nome())
    self.entry_nome = ctk.CTkEntry(self, textvariable=self.nome_var, width=200)
    self.entry_nome.grid(row=0, column=1, columnspan=2, padx=10, pady=10, sticky="w")
    # self.entry_nome.insert(0, responsavel.get_nome())

    ctk.CTkLabel(master=self, text="Telefone:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
    self.telefone_var = ctk.StringVar(master=self, value=responsavel.get_telefone())
    self.entry_telefone = ctk.CTkEntry(self, textvariable=self.telefone_var, width=110)
    self.entry_telefone.grid(row=1, column=1, columnspan=2, padx=10, pady=10, sticky="w")
    # self.entry_telefone.insert(0, responsavel.get_telefone())

    ctk.CTkLabel(master=self, text="Endereço:").grid(row=2, column=0, padx=10, pady=10, sticky="w")
    self.endereco_var = ctk.StringVar(master=self, value=responsavel.get_endereco())
    self.entry_endereco = ctk.CTkEntry(self, textvariable=self.endereco_var, width=200)
    self.entry_endereco.grid(row=2, column=1, columnspan=2, padx=10, pady=10)
    # self.entry_endereco.insert(0, responsavel.get_endereco())

    # Botão para salvar o registro
    ctk.CTkButton(master=self, text="Salvar", command=self.salvar_registro).grid(row=4, column=1, pady=10, padx=10, sticky="w")

    self.mostrar_registro(responsavel)
    self.grab_set()

  def mostrar_registro(self, responsavel: Responsavel):
    # Preencher os campos de entrada com os valores do registro
    self.nome_var.set(responsavel.get_nome())
    self.telefone_var.set(responsavel.get_telefone())
    self.endereco_var.set(responsavel.get_endereco()) 

  def salvar_registro(self):
    # Atualizar os atributos da espécie com os valores dos campos de entrada
    self.responsavel.set_nome(self.nome_var.get())
    self.responsavel.set_telefone(self.telefone_var.get())
    self.responsavel.set_endereco(self.endereco_var.get())
    if self.responsavel.get_id() == -1:
      responsavel_dao = ResponsavelDao()
      responsavel_dao.inserir(self.responsavel)
      self.mbox = CTkMessagebox(master=self, title="Inserir", message="Registro inserido com sucesso!")
    else:
      responsavel_dao = ResponsavelDao()
      responsavel_dao.alterar(self.responsavel)
      self.mbox = CTkMessagebox(master=self, title="Alterar", message="Registro alterado com sucesso!")

    # Fechar a janela após salvar
    self.master.atualizar_tabela()
    self.wait_window(self.mbox)
    self.destroy()
