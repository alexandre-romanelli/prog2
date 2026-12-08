
from typing import List

from entidade.especie import Especie


class EspecieDao:
    def buscar_por_id(self, id: int) -> Especie:
        # Abrir arquivo texto "txt_file/especie.txt"
        arquivo = open("txt_file/especie.txt", "r")
        # Ler quantidade de registros
        arquivo.readline() 
        quantidade_registros = int(arquivo.readline().strip())
        arquivo.readline()
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        for i in range(quantidade_registros):
            especie_id = int(arquivo.readline().strip())
            especie_nome = arquivo.readline().strip()
            if especie_id == id:
                especie = Especie(especie_id, especie_nome)
                arquivo.close()
                return especie
        return None

    def listar(self) -> List[Especie]:
        # Abrir arquivo texto "txt_file/especie.txt"
        arquivo = open("txt_file/especie.txt", "r")
        # Ler quantidade de registros
        lista_linhas = arquivo.readlines()
        quantidade_registros = int(lista_linhas[1].strip())
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        lista_especies = []
        for i in range(quantidade_registros):
            especie_id = int(lista_linhas[3 + i * 2].strip())
            especie_nome = lista_linhas[3 + i * 2 + 1].strip()
            especie = Especie(especie_id, especie_nome)
            lista_especies.append(especie)
        return lista_especies

    def salvar_lista_de_especies_em_arquivo_texto(self, lista_especies: List[Especie]):
        # Abrir arquivo texto "txt_file/especie.txt"
        arquivo = open("txt_file/especie.txt", "w")
        # Escrever quantidade de registros
        arquivo.write("[Quantidade de registros]\n")
        arquivo.write(str(len(lista_especies)) + "\n")
        arquivo.write("[Registros]\n")
        # Percorre a lista de espécies e escreve no arquivo
        for especie in lista_especies:
            arquivo.write(str(especie.get_id()) + "\n")
            arquivo.write(especie.get_nome() + "\n")
        arquivo.close()

    def obter_maior_id(self) -> int:
        lista_especies = self.listar()
        if len(lista_especies) == 0:
            return 0
        else:
            maior_id = max([especie.get_id() for especie in lista_especies])
            return maior_id

    def inserir(self, especie: Especie) -> bool:
        novo_id = self.obter_maior_id() + 1
        especie.set_id(novo_id)
        lista_especies = self.listar()
        lista_especies.append(especie)
        self.salvar_lista_de_especies_em_arquivo_texto(lista_especies)
        return True

    def alterar(self, especie: Especie) -> bool:
        lista_especies = self.listar()
        for especie_da_lista in lista_especies:
            if especie_da_lista.get_id() == especie.get_id():
                especie_da_lista.set_nome(especie.get_nome())
                self.salvar_lista_de_especies_em_arquivo_texto(lista_especies)
                return True
        return False

    def excluir(self, especie_id):
        lista_especies = self.listar()
        for especie_da_lista in lista_especies:
            if especie_da_lista.get_id() == especie_id:
                self.salvar_lista_de_especies_em_arquivo_texto(lista_especies)
                lista_especies.remove(especie_da_lista)
                return True
        return False
