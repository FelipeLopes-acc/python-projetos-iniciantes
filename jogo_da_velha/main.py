import random

VITORIAS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def mostrar(tab):
    print()
    for linha in range(3):
        print(" " + " | ".join(tab[linha*3:linha*3+3]))
        if linha < 2:
            print("---+---+---")

def vencedor(tab):
    for a,b,c in VITORIAS:
        if tab[a] == tab[b] == tab[c] and tab[a] in ("X","O"):
            return tab[a]
    return None

def main():
    modo = input("1 Duas pessoas  2 Contra computador: ").strip()
    if modo not in ("1","2"):
        print("Opcao invalida.")
        return
    tab = list("123456789")
    jogador = "X"
    while True:
        mostrar(tab)
        if modo == "2" and jogador == "O":
            casa = random.choice([i for i,x in enumerate(tab) if x not in ("X","O")])
            print(f"Computador escolheu {casa + 1}.")
        else:
            try:
                casa = int(input(f"Jogador {jogador}, escolha uma casa (1-9): ")) - 1
                if not 0 <= casa < 9 or tab[casa] in ("X","O"):
                    raise ValueError
            except ValueError:
                print("Casa invalida ou ocupada.")
                continue
        tab[casa] = jogador
        if vencedor(tab):
            mostrar(tab)
            print("Voce venceu!" if modo == "2" and jogador == "X" else f"Jogador {jogador} venceu!")
            break
        if all(x in ("X","O") for x in tab):
            mostrar(tab)
            print("Empate!")
            break
        jogador = "O" if jogador == "X" else "X"

if __name__ == "__main__":
    main()
