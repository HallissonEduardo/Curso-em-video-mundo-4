from abc import ABC, abstractmethod

# Um desafio que ajuda a fixa o conceito de heranca e abstração.

class BebidaQuente(ABC):

    def prepara (self):
        print("---- iniciando preparo ---")
        self.ferver_agua()
        self.misturar()
        self.servir()
        print("---- finalizando preparo ---\n")

    def ferver_agua (self):
        print("1. Fervendo a agua a 100 graus Celsius.")

    @abstractmethod
    def misturar (self):
        pass

    @abstractmethod
    def servir (self):
        pass



class Cafe(BebidaQuente):

    def misturar (self):
        print("2. Passando agua pressurizada pelo pó de café moido.")

    def servir (self):
       print("3. Servindo em uma xicara pequena.")



class Cha(BebidaQuente):

    def misturar (self):
        print("2. Mergulhando o sachê de ervas na água.")

    def servir (self):
       print("3. Servindo em uma caneca de porcelana com limão.")

class Leite(BebidaQuente):

    def misturar (self):
        print("2. Passando vapor pressurizada pelo bico do leite.")

    def servir (self):
        print("3. Servindo na caneca grande e ja com o café")







