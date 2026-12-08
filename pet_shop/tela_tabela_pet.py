from CTkMessagebox import CTkMessagebox
import customtkinter as ctk
from tkinter import ttk

from dao.pet_dao import PetDao
from entidade.pet import Pet
from tela_registro_pet import Tela_Registro_Pet

class Tela_Tabela_Pet(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.title("Tabela de Pets")
        self.geometry("690x310")

        # Criar painel de botões
        frame_botoes = ctk.CTkFrame(self)
        frame_botoes.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        ctk.CTkButton(master=frame_botoes,
                      text="Novo", 
                      command=self.novo_registro).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkButton(master=frame_botoes, 
                      text="Alterar", 
                      command=self.alterar_registro).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkButton(master=frame_botoes, 
                      text="Excluir", 
                      command=self.excluir_registro).grid(row=0, column=2, padx=5, pady=5)

        style = ttk.Style()
        style.theme_use('alt') 
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"), padding=(5, 4))
        style.configure("Treeview", font=("Arial", 10))
        style.configure('Treeview', rowheight=25)

        # Criar Treeview para exibir a tabela de pets
        self.tree = ttk.Treeview(self, columns=("Responsável", "Nome do pet", "Gênero", "Espécie", "Raça", "Nascimento"), show="headings")
        self.tree.heading("Responsável", text="Responsável", anchor="w")
        self.tree.column("Responsável", width=150, anchor="w")
        self.tree.heading("Nome do pet", text="Nome do pet", anchor="w")
        self.tree.column("Nome do pet", width=150, anchor="w")
        self.tree.heading("Gênero", text="Gênero", anchor="w")
        self.tree.column("Gênero", width=80, anchor="w")
        self.tree.heading("Espécie", text="Espécie", anchor="w")
        self.tree.column("Espécie", width=150, anchor="w")
        self.tree.heading("Raça", text="Raça", anchor="w")
        self.tree.column("Raça", width=150, anchor="w")
        self.tree.heading("Nascimento", text="Nascimento", anchor="w")
        self.tree.column("Nascimento", width=120, anchor="w")
        self.tree.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        # Preencher a tabela com os dados dos pets
        self.preencher_tabela()

        self.grab_set()

    def preencher_tabela(self):
        selecionado = self.tree.selection()
        pet_dao = PetDao()
        self.lista_pets = pet_dao.listar()

        for pet in self.lista_pets:
            self.tree.insert("", "end", values=(pet.get_responsavel().get_nome(), 
                                                pet.get_nome(), 
                                                "Macho" if pet.get_genero() == "M" else "Fêmea",
                                                pet.get_especie().get_nome(), 
                                                pet.get_raca().get_nome(), 
                                                pet.get_nascimento()))

        if selecionado:
          self.tree.selection_set(selecionado)
        else:
          if self.tree.get_children():
                self.tree.selection_set(self.tree.get_children()[0])

    def limpar_tabela(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

    def novo_registro(self):
        registro = Pet(id=-1, responsavel=None, nome="", genero="", especie=None, raca=None, nascimento="")
        self.tela_registro = Tela_Registro_Pet(master=self, registro=registro)

    def alterar_registro(self):
        registro = self.obter_registro_selecionado()
        if registro:
            self.tela_registro = Tela_Registro_Pet(master=self, registro=registro)

    def excluir_registro(self):
        registro = self.obter_registro_selecionado()
        resposta = CTkMessagebox(title="Excluir", message="Deseja realmente excluir o registro?", icon="question", option_1="Sim", option_2="Não")
        if resposta.get() == "Sim":
            if registro:
                pet_dao = PetDao()
                pet_dao.excluir(registro.get_id())
                self.atualizar_tabela()
                CTkMessagebox(title="Excluir", message="Registro excluído com sucesso!")

    def obter_registro_selecionado(self):
        item_selecionado = self.tree.selection()
        ind = self.tree.index(item_selecionado)
        if ind >= 0 and ind < len(self.lista_pets):
            return self.lista_pets[ind]
        return None

    def atualizar_tabela(self):
        self.limpar_tabela()
        self.preencher_tabela()

if __name__ == "__main__":
    app = ctk.CTk()
    tela_tabela_pet = Tela_Tabela_Pet(master=app)
    app.mainloop()