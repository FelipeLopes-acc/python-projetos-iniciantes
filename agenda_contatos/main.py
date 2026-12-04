import json
from pathlib import Path

ARQUIVO = Path(__file__).with_name("contatos.json")

def carregar():
    if not ARQUIVO.exists():
        return []
    try:
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print("Nao foi possivel ler contatos.json.")
        return []

def salvar(contatos):
    ARQUIVO.write_text(json.dumps(contatos, ensure_ascii=False, indent=2), encoding="utf-8")

def listar(contatos):
    if not contatos:
        print("Agenda vazia.")
    for i, c in enumerate(contatos, 1):
        print(f"{i}. {c['nome']} | {c['telefone']} | {c['email']}")

def main():
    contatos = carregar()
    while True:
        print("\n=== Agenda de contatos ===\n1 Listar  2 Adicionar  3 Buscar  4 Remover  0 Sair")
        op = input("Escolha: ").strip()
        if op == "1":
            listar(contatos)
        elif op == "2":
            nome = input("Nome: ").strip()
            telefone = input("Telefone: ").strip()
            email = input("Email (opcional): ").strip()
            if nome and telefone:
                contatos.append({"nome": nome, "telefone": telefone, "email": email})
                salvar(contatos)
                print("Contato salvo.")
            else:
                print("Nome e telefone sao obrigatorios.")
        elif op == "3":
            termo = input("Nome para buscar: ").casefold().strip()
            listar([c for c in contatos if termo in c["nome"].casefold()])
        elif op == "4":
            listar(contatos)
            if contatos:
                try:
                    i = int(input("Numero para remover: ")) - 1
                    if not 0 <= i < len(contatos):
                        raise ValueError
                    removido = contatos.pop(i)
                    salvar(contatos)
                    print(f"Removido: {removido['nome']}")
                except ValueError:
                    print("Numero invalido.")
        elif op == "0":
            break
        else:
            print("Opcao invalida.")

if __name__ == "__main__":
    main()
