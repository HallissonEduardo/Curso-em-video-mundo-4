from personagem_rpg import *

def main():
    p1 = Guerreiro("laxus", 17000)


    p2 = Mago("jeronimo", 10000)


    p1.atacar(p2, 2000)
    print("----------------------------------------")
    p2.atacar(p1, 30)
    print("----------------------------------------")
    p2.curar()
    print("----------------------------------------")
    p1.curar()


if __name__ == '__main__':
    main()