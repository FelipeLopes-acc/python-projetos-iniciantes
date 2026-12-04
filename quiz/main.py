import json
from pathlib import Path

ARQUIVO = Path(__file__).with_name("perguntas.json")
INICIAIS = [
    {"pergunta": "Qual e a capital do Brasil?", "resposta": "Brasilia"},
    {"pergunta": "Quanto e 7 x 8?", "resposta": "56"},
    {"pergunta": "Qual linguagem este projeto usa?", "resposta": "Python"},
]

def salvar(perguntas):
    ARQUIVO.write_text(json.dumps(perguntas, ensure_ascii=False, indent=2), encoding="utf-8")

def carregar():
    if not ARQUIVO.exists():
        salvar(INICIAIS)
    try:
        dados = json.loads(ARQUIVO.read_text(encoding="utf-8"))
        return dados if isinstance(dados, list) else []
    except (OSError, json.JSONDecodeError):
        print("Nao foi possivel ler perguntas.json.")
        return []

def main():
    perguntas = carregar()
    while True:
        print("\n=== Quiz ===\n1 Jogar  2 Adicionar pergunta  3 Ver perguntas  0 Sair")
        op = input("Escolha: ").strip()
        if op == "1":
            pontos = 0
            for i, item in enumerate(perguntas, 1):
                resposta = input(f"{i}. {item['pergunta']} ").strip()
                if resposta.casefold() == item["resposta"].casefold():
                    print("Correto!")
                    pontos += 1
                else:
                    print(f"A resposta era {item['resposta']}.")
            print(f"Pontuacao: {pontos}/{len(perguntas)}")
        elif op == "2":
            pergunta = input("Pergunta: ").strip()
            resposta = input("Resposta correta: ").strip()
            if pergunta and resposta:
                perguntas.append({"pergunta": pergunta, "resposta": resposta})
                salvar(perguntas)
        elif op == "3":
            for i, item in enumerate(perguntas, 1):
                print(f"{i}. {item['pergunta']}")
        elif op == "0":
            break
        else:
            print("Opcao invalida.")

if __name__ == "__main__":
    main()
