import json
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

ARQUIVO = Path(__file__).with_name("gastos.json")

def carregar():
    if not ARQUIVO.exists():
        return []
    try:
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print("Nao foi possivel ler gastos.json.")
        return []

def salvar(gastos):
    ARQUIVO.write_text(json.dumps(gastos, ensure_ascii=False, indent=2), encoding="utf-8")

def main():
    gastos = carregar()
    while True:
        print("\n=== Controle de gastos ===\n1 Registrar  2 Resumo por categoria  3 Listar  0 Sair")
        op = input("Escolha: ").strip()
        if op == "1":
            descricao = input("Descricao: ").strip()
            categoria = input("Categoria: ").strip()
            try:
                valor = Decimal(input("Valor (ex.: 20,50): ").replace(",", ".").strip())
            except InvalidOperation:
                print("Valor invalido.")
                continue
            if not descricao or not categoria or valor <= 0:
                print("Informe descricao, categoria e valor positivo.")
                continue
            gastos.append({"descricao": descricao, "categoria": categoria, "valor": f"{valor:.2f}", "data": date.today().isoformat()})
            salvar(gastos)
        elif op == "2":
            totais = {}
            for item in gastos:
                cat = item["categoria"]
                totais[cat] = totais.get(cat, Decimal("0")) + Decimal(item["valor"])
            if not totais:
                print("Ainda nao ha gastos.")
            for cat, total in sorted(totais.items()):
                print(f"{cat}: R$ {total:.2f}")
            if totais:
                print(f"Total geral: R$ {sum(totais.values(), Decimal('0')):.2f}")
        elif op == "3":
            for item in gastos:
                print(f"{item['data']} | {item['categoria']} | R$ {item['valor']} | {item['descricao']}")
            if not gastos:
                print("Ainda nao ha lancamentos.")
        elif op == "0":
            break
        else:
            print("Opcao invalida.")

if __name__ == "__main__":
    main()
