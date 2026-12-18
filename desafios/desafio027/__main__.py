from personagem_rpg import Guerreiro, Mago


def main():

    player_guerreiro = Guerreiro("Laxus", 17000)
    player_mago = Mago("Jerônimo", 10000)

    player_guerreiro.atacar(player_mago, 2000)
    print("-" * 40)

    player_mago.atacar(player_guerreiro, 30)
    print("-" * 40)

    player_mago.curar()

    print("-" * 60)
    player_guerreiro.curar()# add interações ao game


if __name__ == "__main__":
    main()
