from typing import List

from CTkMessagebox import CTkMessagebox
import customtkinter as ctk
from tkinter import ttk

from entidade.responsavel import Responsavel
from dao.responsavel_dao import ResponsavelDao
from tela_registro_responsavel import Tela_Registro_Responsavel


class Tela_Tabela_Responsavel(ctk.CTkToplevel):
    lista_responsaveis: List[Responsavel]

    def __init__(self, master=None):
        super().__init__(master)
        self.title("Tabela de Responsáveis")
        self.geometry("465x310")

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
        # style.theme_use('clam')
        style.theme_use('alt') 
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"), padding=(5, 4))
        style.configure("Treeview", font=("Arial", 10))
        style.configure('Treeview', rowheight=25)

        # Criar Treeview para exibir a tabela de espécies
        self.tree = ttk.Treeview(self, columns=("Nome", "Telefone", "Endereço"), show="headings")
        self.tree.heading("Nome", text="Nome", anchor="w")
        self.tree.column("Nome", width=150, anchor="w")
        self.tree.heading("Telefone", text="Telefone", anchor="w")
        self.tree.column("Telefone", width=120, anchor="w")
        self.tree.heading("Endereço", text="Endereço", anchor="w")
        self.tree.column("Endereço", width=200, anchor="w")
        self.tree.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        # Preencher a tabela com os dados das espécies
        self.preencher_tabela()

        self.grab_set()

    def limpar_tabela(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

    def preencher_tabela(self):
        selecionado = self.tree.selection()
        responsavel_dao = ResponsavelDao()
        self.lista_responsaveis = responsavel_dao.listar()

        for responsavel in self.lista_responsaveis:
            self.tree.insert("", "end", values=(responsavel.get_nome(), responsavel.get_telefone(), responsavel.get_endereco()))

        if not selecionado:
            if self.tree.get_children():
                self.tree.selection_add(self.tree.get_children()[0])
                selecionado = [ self.tree.get_children()[0] ]

    def novo_registro(self):
        registro = Responsavel(id=-1, nome="", telefone="", endereco="")
        self.tela_registro = Tela_Registro_Responsavel(self, registro)

    def alterar_registro(self):
        registro = self.obter_registro_selecionado()
        if registro:
            self.tela_registro = Tela_Registro_Responsavel(self, registro)

    def excluir_registro(self):
        registro = self.obter_registro_selecionado()
        resposta = CTkMessagebox(title="Excluir", message="Deseja realmente excluir o registro?", icon="question", option_1="Sim", option_2="Não")
        if resposta.get() == "Sim":
            if registro:
                responsavel_dao = ResponsavelDao()
                responsavel_dao.excluir(registro.get_id())
                self.atualizar_tabela()
                CTkMessagebox(title="Excluir", message="Registro excluído com sucesso!")

    def obter_registro_selecionado(self):
        item_selecionado = self.tree.selection()
        ind = self.tree.index(item_selecionado)
        if ind >= 0 and ind < len(self.lista_responsaveis):
            return self.lista_responsaveis[ind]
        return None

    def atualizar_tabela(self):
        self.limpar_tabela()
        self.preencher_tabela()

if __name__ == "__main__":
    app = Tela_Tabela_Responsavel()
    app.mainloop()
