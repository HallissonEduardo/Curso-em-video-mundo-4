import random
from abc import ABC, abstractmethod


class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self._vida = vida  # Protegido para aplicar encapsulamento
        self.golpes = []

    @property
    def vida(self):
        return self._vida

    def atacar(self, alvo, forca):
        if self._vida > 0 and alvo.vida > 0:
            golpe = random.choice(self.golpes)
            print(f"{self.nome} atacou {alvo.nome} com {golpe}.")
            alvo.receber_dano(forca)
        else:
            print("Um morto não pode atacar ou ser atacado.")

    def receber_dano(self, dano):
        fator = random.randint(0, dano)
        if fator == 0:
            print(f"O golpe falhou! {self.nome} não sofreu dano.")
            return

        self._vida = max(0, self._vida - fator)
        print(f"{self.nome} sofreu {fator} de dano. Vida restante: {self._vida}")

    def status(self):
        pass#####

    def xp(self):
        pass#####

    @abstractmethod
    def curar(self):
        pass


class Guerreiro(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Golpes de foice", "Ataque Giratório"]

    def curar(self):
        fator = random.randint(0, 500)
        if fator == 0:
            print(f"{self.nome} tentou tomar a poção, mas a cura falhou!")
            return

        self._vida += fator
        print(f"{self.nome} tomou a poção de cura e recuperou {fator} pontos de vida.")


class Mago(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de Gelo", "Amaterasu", "Foice de Sangue", "Void"] # Necessario trabalhar nas habilidades!

    def curar(self):
        fator = random.randint(0, 500)
        if fator == 0:
            print(f"{self.nome} tentou conjurar a magia, mas a cura falhou!")
            return

        self._vida += fator
        print(f"{self.nome} fez uma magia de cura e recuperou {fator} pontos de vida.")
