import random
from abc import ABC, abstractmethod

# Se golpe for igual a zero o golpe falhou e se a cura for igual a zero a cura falhou, adicionar sistyema de itens tambem
"""
devo adicionar mais contextos neste desafio, e aplicar encapsulamentoi assim que terminar as aulas sobre
"""
class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []

    def atacar(self, alvo, forca):
        if self.vida > 0 and alvo.vida > 0:
            golpe = self.golpes[random.randrange(0, len(self.golpes))]

            print(f"{self.nome} atacou {alvo.nome} com um {golpe}")
            alvo.receber_dano(forca)
        else:
            print("um morto não pode atacar ou ser atacado")

    def receber_dano(self, dano):
        fator = random.randint(0, dano)
        self.vida -= fator
        if self.vida <= 0: # esse metodo não deveria ser chamado diretamente, devo aplicar encapsumalmento nele mais a frente
            self.vida = 0
        print(f"O {self.nome} recebeu {fator} de dano")

    def status(self):
        pass

    def xp(self):
        pass

    @abstractmethod
    def curar(self):
        pass

class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Golpes de foice", "ataque Giratorio"]


    def curar(self):
        fator = random.randint(0, 500)
        self.vida += fator
        print(f"{self.nome} tomou a poção de cura e recuperou {fator}pontos de vida")

class Mago(Personagem):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de Gelo", "Amaterasu", "Foice de Sangue"]

    def curar(self):
        fator = random.randint(0, 500)
        self.vida += fator
        print(f"{self.nome} fez uma magia de cura e recuperou {fator}pontos de vida")

