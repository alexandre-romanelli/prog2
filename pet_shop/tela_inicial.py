import customtkinter as ctk
from tela_tabela_especie import Tela_Tabela_Especie
from tela_tabela_pet import Tela_Tabela_Pet
from tela_tabela_raca import Tela_Tabela_Raca
from tela_tabela_responsavel import Tela_Tabela_Responsavel

class Tela_Inicial(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Pet Shop")
        self.geometry("300x200")
        self.resizable(False, False)

        ctk.CTkButton(master=self, text="Registros de Responsáveis", width=200, command=self.abrir_tela_responsavel).pack(pady=10)
        ctk.CTkButton(master=self, text="Registros de Espécies", width=200, command=self.abrir_tela_especie).pack(pady=10)
        ctk.CTkButton(master=self, text="Registros de Raças", width=200, command=self.abrir_tela_raca).pack(pady=10)
        ctk.CTkButton(master=self, text="Registros de Pets", width=200, command=self.abrir_tela_pet).pack(pady=10)

    def abrir_tela_responsavel(self):
        Tela_Tabela_Responsavel(master=self)

    def abrir_tela_especie(self):
        Tela_Tabela_Especie(master=self)

    def abrir_tela_raca(self):
        Tela_Tabela_Raca(master=self)

    def abrir_tela_pet(self):
        Tela_Tabela_Pet(master=self)

if __name__ == "__main__":
    app = Tela_Inicial()
    app.mainloop()
