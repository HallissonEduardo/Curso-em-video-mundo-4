from cafeteria import *

def main():
    cafe = Cafe()
    cha = Cha()
    leite = Leite()

    cafe.prepara()
    cha.prepara()
    leite.prepara()

if __name__ == "__main__":
    main()