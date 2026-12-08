
from typing import List

from dao.especie_dao import EspecieDao
from entidade.raca import Raca


class RacaDao:
    def buscar_por_id(self, id: int) -> Raca:
        # Abrir arquivo texto "txt_file/raca.txt"
        arquivo = open("txt_file/raca.txt", "r")
        # Ler quantidade de registros
        arquivo.readline() 
        quantidade_registros = int(arquivo.readline().strip())
        arquivo.readline()
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        for i in range(quantidade_registros):
            raca_id = int(arquivo.readline().strip())
            raca_id_especie = int(arquivo.readline().strip())
            raca_nome = arquivo.readline().strip()
            if raca_id == id:
                especie = EspecieDao().buscar_por_id(raca_id_especie)
                raca = Raca(raca_id, especie, raca_nome)
                arquivo.close()
                return raca
        return None

    def listar(self) -> List[Raca]:
        # Abrir arquivo texto "txt_file/raca.txt"
        arquivo = open("txt_file/raca.txt", "r")
        # Ler quantidade de registros
        lista_linhas = arquivo.readlines()
        quantidade_registros = int(lista_linhas[1].strip())
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        inicio_registros = 3
        linhas_por_registro = 3
        lista_racas = []
        for i in range(quantidade_registros):
            raca_id = int(lista_linhas[inicio_registros + i * linhas_por_registro].strip())
            raca_id_especie = int(lista_linhas[inicio_registros + i * linhas_por_registro + 1].strip())
            raca_nome = lista_linhas[inicio_registros + i * linhas_por_registro + 2].strip()
            especie = EspecieDao().buscar_por_id(raca_id_especie)
            raca = Raca(raca_id, especie, raca_nome)
            lista_racas.append(raca)
        return lista_racas

    def salvar_lista_de_racas_em_arquivo_texto(self, lista_racas: List[Raca]):
        # Abrir arquivo texto "txt_file/raca.txt"
        arquivo = open("txt_file/raca.txt", "w")
        # Escrever quantidade de registros
        arquivo.write("[Quantidade de registros]\n")
        arquivo.write(str(len(lista_racas)) + "\n")
        arquivo.write("[Registros]\n")
        # Percorre a lista de racas e escreve no arquivo
        for raca in lista_racas:
            arquivo.write(str(raca.get_id()) + "\n")
            arquivo.write(str(raca.get_especie().get_id()) + "\n")
            arquivo.write(raca.get_nome() + "\n")
        arquivo.close()

    def obter_maior_id(self) -> int:
        lista_racas = self.listar()
        if len(lista_racas) == 0:
            return 0
        else:
            maior_id = max([raca.get_id() for raca in lista_racas])
            return maior_id

    def inserir(self, raca: Raca) -> bool:
        novo_id = self.obter_maior_id() + 1
        raca.set_id(novo_id)
        lista_racas = self.listar()
        lista_racas.append(raca)
        self.salvar_lista_de_racas_em_arquivo_texto(lista_racas)
        return True

    def alterar(self, raca: Raca) -> bool:
        lista_racas = self.listar()
        for raca_da_lista in lista_racas:
            if raca_da_lista.get_id() == raca.get_id():
                raca_da_lista.set_especie(raca.get_especie())
                raca_da_lista.set_nome(raca.get_nome())
                self.salvar_lista_de_racas_em_arquivo_texto(lista_racas)
                return True

    def excluir(self, raca_id):
        lista_racas = self.listar()
        for raca_da_lista in lista_racas:
            if raca_da_lista.get_id() == raca_id:
                lista_racas.remove(raca_da_lista)
                self.salvar_lista_de_racas_em_arquivo_texto(lista_racas)
                return True
