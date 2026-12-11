from transportes import *
from rich import print, inspect
from rich.table import Table


def main():
    dist = int(input("Distancia em km: "))

    viagem = [Moto(dist), Caminhao(dist), Drone(dist)]

    inspect(viagem)

    tabela = Table(title="Tabela de Fretes")
    tabela.add_column("Distancia")
    tabela.add_column("Tipo")
    tabela.add_column("Frete")

    for item in viagem:
        tabela.add_row(f"{dist}", f"{type(item).__name__}", f"{item.calc_frete()}")

    print(tabela)

    """entrega = Drone(dist)
    print(f"Frete de {type(entrega).__name__} em {dist}km {entrega.calc_frete()}")"""
    # type(entrega).__name__ faz aparecer o nome da class
    # Adicionar variacoes de peso e tamanho no exercicio

if __name__ == '__main__':
    main()