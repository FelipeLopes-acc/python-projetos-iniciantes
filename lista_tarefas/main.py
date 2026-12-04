import json
from pathlib import Path

ARQUIVO = Path(__file__).with_name("tarefas.json")

def carregar():
    if not ARQUIVO.exists():
        return []
    try:
        dados = json.loads(ARQUIVO.read_text(encoding="utf-8"))
        return dados if isinstance(dados, list) else []
    except (OSError, json.JSONDecodeError):
        print("Nao foi possivel ler tarefas.json. Confira o arquivo.")
        return None

def salvar(tarefas):
    ARQUIVO.write_text(json.dumps(tarefas, ensure_ascii=False, indent=2), encoding="utf-8")

def listar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
    for i, tarefa in enumerate(tarefas, 1):
        print(f"{i}. [{'x' if tarefa['concluida'] else ' '}] {tarefa['texto']}")

def main():
    tarefas = carregar()
    if tarefas is None:
        return
    while True:
        print("\n=== Lista de tarefas ===\n1 Listar  2 Adicionar  3 Concluir  4 Remover  0 Sair")
        op = input("Escolha: ").strip()
        if op == "1":
            listar(tarefas)
        elif op == "2":
            texto = input("Nova tarefa: ").strip()
            if texto:
                tarefas.append({"texto": texto, "concluida": False})
                salvar(tarefas)
        elif op in ("3", "4"):
            listar(tarefas)
            try:
                i = int(input("Numero da tarefa: ")) - 1
                if not 0 <= i < len(tarefas):
                    raise ValueError
            except ValueError:
                print("Numero invalido.")
                continue
            if op == "3":
                tarefas[i]["concluida"] = True
            else:
                tarefas.pop(i)
            salvar(tarefas)
        elif op == "0":
            break
        else:
            print("Opcao invalida.")

if __name__ == "__main__":
    main()
