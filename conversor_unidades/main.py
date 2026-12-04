def numero(mensagem):
    try:
        return float(input(mensagem).strip().replace(",", "."))
    except ValueError:
        print("Digite um numero valido.")
        return None

def main():
    while True:
        print("\n=== Conversor ===\n1 Temperatura  2 Km para metros  3 Kg para gramas  0 Sair")
        op = input("Escolha: ").strip()
        if op == "0":
            break
        if op == "1":
            valor = numero("Temperatura: ")
            if valor is None:
                continue
            sentido = input("1 Celsius para Fahrenheit  2 Fahrenheit para Celsius: ").strip()
            if sentido == "1":
                print(f"{valor} C = {valor * 9 / 5 + 32:.2f} F")
            elif sentido == "2":
                print(f"{valor} F = {(valor - 32) * 5 / 9:.2f} C")
            else:
                print("Opcao invalida.")
        elif op in ("2", "3"):
            valor = numero("Valor: ")
            if valor is not None:
                unidade = "metros" if op == "2" else "gramas"
                print(f"Resultado: {valor * 1000:.2f} {unidade}")
        else:
            print("Opcao invalida.")

if __name__ == "__main__":
    main()
