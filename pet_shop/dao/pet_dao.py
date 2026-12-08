
from typing import List

from dao.especie_dao import EspecieDao
from dao.raca_dao import RacaDao
from dao.responsavel_dao import ResponsavelDao
from entidade.pet import Pet
from entidade.raca import Raca


class PetDao:
    def buscar_por_id(self, id: int) -> Pet:
        # Abrir arquivo texto "txt_file/pet.txt"
        arquivo = open("txt_file/pet.txt", "r")
        # Ler quantidade de registros
        arquivo.readline() 
        quantidade_registros = int(arquivo.readline().strip())
        arquivo.readline()
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        for i in range(quantidade_registros):
            pet_id = int(arquivo.readline().strip())
            pet_responsavel_id = int(arquivo.readline().strip())
            pet_nome = arquivo.readline().strip()
            pet_genero = arquivo.readline().strip()[0]
            pet_especie_id = int(arquivo.readline().strip())
            pet_raca_id = int(arquivo.readline().strip())
            pet_nascimento = arquivo.readline().strip()
            if pet_id == id:
                responsavel = ResponsavelDao().buscar_por_id(pet_responsavel_id)
                especie = EspecieDao().buscar_por_id(pet_especie_id)
                raca = RacaDao().buscar_por_id(pet_raca_id)
                pet = Pet(pet_id, responsavel, pet_nome, pet_genero, especie, raca, pet_nascimento)
                arquivo.close()
                return pet
        arquivo.close()
        return None

    def listar(self) -> List[Pet]:
        # Abrir arquivo texto "txt_file/pet.txt"
        arquivo = open("txt_file/pet.txt", "r")
        lista_linhas = arquivo.readlines()
        arquivo.close()
        # Ler quantidade de registros
        quantidade_registros = int(lista_linhas[1].strip())
        # Percorre as linhas do arquivo e busca o registro com o id correspondente
        inicio_registros = 3
        linhas_por_registro = 7
        lista_pets = []
        for i in range(quantidade_registros):
            pet_id = int(lista_linhas[inicio_registros + i * linhas_por_registro].strip())
            pet_responsavel_id = int(lista_linhas[inicio_registros + i * linhas_por_registro + 1].strip())
            pet_nome = lista_linhas[inicio_registros + i * linhas_por_registro + 2].strip()
            pet_genero = lista_linhas[inicio_registros + i * linhas_por_registro + 3].strip()[0]
            pet_especie_id = int(lista_linhas[inicio_registros + i * linhas_por_registro + 4].strip())
            pet_raca_id = int(lista_linhas[inicio_registros + i * linhas_por_registro + 5].strip())
            pet_nascimento = lista_linhas[inicio_registros + i * linhas_por_registro + 6].strip()
            responsavel = ResponsavelDao().buscar_por_id(pet_responsavel_id)
            especie = EspecieDao().buscar_por_id(pet_especie_id)
            raca = RacaDao().buscar_por_id(pet_raca_id)
            pet = Pet(pet_id, responsavel, pet_nome, pet_genero, especie, raca, pet_nascimento)
            lista_pets.append(pet)
        return lista_pets

    def salvar_lista_de_pets_em_arquivo_texto(self, lista_pets: List[Pet]):
        # Abrir arquivo texto "txt_file/pet.txt"
        arquivo = open("txt_file/pet.txt", "w")
        # Escrever quantidade de registros
        arquivo.write("[Quantidade de registros]\n")
        arquivo.write(str(len(lista_pets)) + "\n")
        arquivo.write("[Registros]\n")
        # Percorre a lista de pets e escreve no arquivo
        for pet in lista_pets:
            arquivo.write(str(pet.get_id()) + "\n")
            arquivo.write(str(pet.get_responsavel().get_id()) + "\n")
            arquivo.write(pet.get_nome() + "\n")
            arquivo.write(pet.get_genero() + "\n")
            arquivo.write(str(pet.get_especie().get_id()) + "\n")
            arquivo.write(str(pet.get_raca().get_id()) + "\n")
            arquivo.write(pet.get_nascimento() + "\n")
        arquivo.close()

    def obter_maior_id(self) -> int:
        lista_pets = self.listar()
        if len(lista_pets) == 0:
            return 0
        else:
            maior_id = max([pet.get_id() for pet in lista_pets])
            return maior_id

    def inserir(self, pet: Pet) -> bool:
        novo_id = self.obter_maior_id() + 1
        pet.set_id(novo_id)
        lista_pets = self.listar()
        lista_pets.append(pet)
        self.salvar_lista_de_pets_em_arquivo_texto(lista_pets)
        return True

    def alterar(self, pet: Pet) -> bool:
        lista_pets = self.listar()
        for pet_da_lista in lista_pets:
            if pet_da_lista.get_id() == pet.get_id():
                pet_da_lista.set_responsavel(pet.get_responsavel())
                pet_da_lista.set_nome(pet.get_nome())
                pet_da_lista.set_genero(pet.get_genero())
                pet_da_lista.set_especie(pet.get_especie())
                pet_da_lista.set_raca(pet.get_raca())
                pet_da_lista.set_nascimento(pet.get_nascimento())
                self.salvar_lista_de_pets_em_arquivo_texto(lista_pets)
                return True
        return False

    def excluir(self, pet_id):
        lista_pets = self.listar()
        for pet_da_lista in lista_pets:
            if pet_da_lista.get_id() == pet_id:
                lista_pets.remove(pet_da_lista)
                self.salvar_lista_de_pets_em_arquivo_texto(lista_pets)
                return True
        return False
    