import customtkinter as ctk
from dao.especie_dao import EspecieDao
from entidade.especie import Especie
from CTkMessagebox import CTkMessagebox

class Tela_Registro_Especie(ctk.CTkToplevel):
    def __init__(self, master, especie: Especie):
        super().__init__(master)
        self.master = master
        self.especie = especie
        self.title("Registro de Espécie")
        self.geometry("335x110")

        # Criar campos de entrada para os atributos da espécie
        ctk.CTkLabel(self, text="Nome:", width=50).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.nome_var = ctk.StringVar(master=self, value=especie.get_nome())
        self.entry_nome = ctk.CTkEntry(self, width=250, textvariable=self.nome_var)
        self.entry_nome.grid(row=0, column=1, padx=10, pady=10)
        self.entry_nome.insert(0, especie.get_nome())

        frame = ctk.CTkFrame(self)
        frame.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        # Botão para salvar o registro
        ctk.CTkButton(frame, text="Salvar", width=100, 
                      command=self.salvar_registro).grid(row=0, column=0,
                                                         padx=10, pady=10, sticky="w")

        self.mostrar_registro(especie)
        self.grab_set()

    def mostrar_registro(self, especie: Especie):
        # Preencher os campos de entrada com os valores do registro
        self.nome_var.set(especie.get_nome())

    def salvar_registro(self):
        # Atualizar os atributos da espécie com os valores dos campos de entrada
        self.especie.set_nome(self.entry_nome.get())
        if self.especie.get_id() == -1:
            especie_dao = EspecieDao()
            especie_dao.inserir(self.especie)
            self.mbox = CTkMessagebox(title="Inserir", message="Registro inserido com sucesso!")
        else:
            especie_dao = EspecieDao()
            especie_dao.alterar(self.especie)
            self.mbox = CTkMessagebox(title="Alterar", message="Registro alterado com sucesso!")

        # Fechar a janela após salvar
        self.master.atualizar_tabela()
        self.wait_window(self.mbox)
        self.destroy()
