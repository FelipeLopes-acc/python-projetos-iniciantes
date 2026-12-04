import secrets
import string

def main():
    try:
        tamanho = int(input("Tamanho da senha (4 a 256): "))
    except ValueError:
        print("Digite um numero.")
        return
    if not 4 <= tamanho <= 256:
        print("Escolha entre 4 e 256.")
        return
    grupos = []
    escolhas = [
        ("Letras minusculas? (s/n): ", string.ascii_lowercase),
        ("Letras maiusculas? (s/n): ", string.ascii_uppercase),
        ("Numeros? (s/n): ", string.digits),
        ("Simbolos? (s/n): ", "!@#$%&*+-_?"),
    ]
    for pergunta, caracteres in escolhas:
        if input(pergunta).strip().lower() == "s":
            grupos.append(caracteres)
    if not grupos:
        print("Escolha ao menos um grupo.")
        return
    senha = [secrets.choice(grupo) for grupo in grupos]
    todos = "".join(grupos)
    senha.extend(secrets.choice(todos) for _ in range(tamanho - len(senha)))
    secrets.SystemRandom().shuffle(senha)
    print("Senha gerada (nao salva):")
    print("".join(senha))

if __name__ == "__main__":
    main()
