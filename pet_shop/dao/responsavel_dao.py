
from typing import List

from entidade.responsavel import Responsavel

class ResponsavelDao:
    def buscar_por_id(self, id: int) -> Responsavel:
        arquivo = open("txt_file/responsavel.txt", "r")
        # Ler quantidade de registros
        arquivo.readline() 
        quantidade_registros = int(arquivo.readline().strip())
        arquivo.readline()
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        for i in range(quantidade_registros):
            responsavel_id = int(arquivo.readline().strip())
            responsavel_nome = arquivo.readline().strip()
            responsavel_telefone = arquivo.readline().strip()
            responsavel_endereco = arquivo.readline().strip()
            if responsavel_id == id:
                responsavel = Responsavel(responsavel_id, responsavel_nome, 
                                          responsavel_telefone, responsavel_endereco)
                arquivo.close()
                return responsavel
        return None

    def listar(self) -> List[Responsavel]:
        arquivo = open("txt_file/responsavel.txt", "r")
        # Ler quantidade de registros
        lista_linhas = arquivo.readlines()
        quantidade_registros = int(lista_linhas[1].strip())
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        linhas_por_registro = 4
        linhas_antes_de_registros = 3
        lista_responsavel = []
        for i in range(quantidade_registros):
            responsavel_id = int(lista_linhas[linhas_antes_de_registros + i * linhas_por_registro].strip())
            responsavel_nome = lista_linhas[linhas_antes_de_registros + i * linhas_por_registro + 1].strip()
            responsavel_telefone = lista_linhas[linhas_antes_de_registros + i * linhas_por_registro + 2].strip()
            responsavel_endereco = lista_linhas[linhas_antes_de_registros + i * linhas_por_registro + 3].strip()
            responsavel = Responsavel(responsavel_id, responsavel_nome, responsavel_telefone, responsavel_endereco)
            lista_responsavel.append(responsavel)
        return lista_responsavel

    def salvar_lista_de_responsaveis_em_arquivo_texto(self, lista_responsavel: List[Responsavel]):
        # Abrir arquivo texto "txt_file/responsavel.txt"
        arquivo = open("txt_file/responsavel.txt", "w")
        # Escrever quantidade de registros
        arquivo.write("[Quantidade de registros]\n")
        arquivo.write(str(len(lista_responsavel)) + "\n")
        arquivo.write("[Registros]\n")
        # Percorre a lista de espécies e escreve no arquivo
        for responsavel in lista_responsavel:
            arquivo.write(str(responsavel.get_id()) + "\n")
            arquivo.write(responsavel.get_nome() + "\n")
            arquivo.write(responsavel.get_telefone() + "\n")
            arquivo.write(responsavel.get_endereco() + "\n")
        arquivo.close()

    def obter_maior_id(self) -> int:
        lista_responsavel = self.listar()
        if len(lista_responsavel) == 0:
            return 0
        else:
            maior_id = max([responsavel.get_id() for responsavel in lista_responsavel])
            return maior_id

    def inserir(self, responsavel: Responsavel) -> bool:
        novo_id = self.obter_maior_id() + 1
        responsavel.set_id(novo_id)
        lista_responsavel = self.listar()
        lista_responsavel.append(responsavel)
        self.salvar_lista_de_responsaveis_em_arquivo_texto(lista_responsavel)
        return True

    def alterar(self, responsavel: Responsavel) -> bool:
        lista_responsavel = self.listar()
        for responsavel_da_lista in lista_responsavel:
            if responsavel_da_lista.get_id() == responsavel.get_id():
                responsavel_da_lista.set_nome(responsavel.get_nome())
                responsavel_da_lista.set_telefone(responsavel.get_telefone())
                responsavel_da_lista.set_endereco(responsavel.get_endereco())
                self.salvar_lista_de_responsaveis_em_arquivo_texto(lista_responsavel)
                return True
        return False

    def excluir(self, responsavel_id: int) -> bool:
        lista_responsavel = self.listar()
        for responsavel_da_lista in lista_responsavel:
            if responsavel_da_lista.get_id() == responsavel_id:
                lista_responsavel.remove(responsavel_da_lista)
                self.salvar_lista_de_responsaveis_em_arquivo_texto(lista_responsavel)
                return True
        return False
