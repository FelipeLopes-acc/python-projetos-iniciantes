import random

NIVEIS = {"1": ("Facil", 50, 10), "2": ("Medio", 100, 7), "3": ("Dificil", 200, 6)}

def main():
    print("=== Jogo de adivinhacao ===\n1 Facil  2 Medio  3 Dificil")
    nivel = NIVEIS.get(input("Dificuldade: ").strip())
    if nivel is None:
        print("Opcao invalida.")
        return
    nome, limite, tentativas = nivel
    secreto = random.randint(1, limite)
    print(f"Tente descobrir um numero entre 1 e {limite} ({nome}).")
    usadas = 0
    while usadas < tentativas:
        try:
            palpite = int(input(f"Tentativa {usadas + 1}/{tentativas}: "))
        except ValueError:
            print("Digite um numero inteiro.")
            continue
        usadas += 1
        if palpite == secreto:
            print(f"Acertou em {usadas} tentativa(s)!")
            return
        print("E maior!" if palpite < secreto else "E menor!")
    print(f"As tentativas acabaram. O numero era {secreto}.")

if __name__ == "__main__":
    main()
