from collections import Counter
from pathlib import Path
import re

def main():
    caminho = input("Caminho do arquivo de texto: ").strip().strip('"')
    arquivo = Path(caminho).expanduser()
    if not arquivo.is_file():
        print("Arquivo nao encontrado.")
        return
    try:
        texto = arquivo.read_text(encoding="utf-8", errors="replace")
    except OSError as erro:
        print(f"Nao foi possivel abrir o arquivo: {erro}")
        return
    palavras = re.findall(r"[^\W_]+(?:['’][^\W_]+)?", texto.casefold(), flags=re.UNICODE)
    frequencia = Counter(palavras)
    print(f"\nArquivo: {arquivo.name}")
    print(f"Caracteres: {len(texto)}")
    print(f"Palavras: {len(palavras)}")
    print(f"Palavras diferentes: {len(frequencia)}")
    print("\n10 palavras mais frequentes:")
    for palavra, quantidade in frequencia.most_common(10):
        print(f"{palavra}: {quantidade}")

if __name__ == "__main__":
    main()
