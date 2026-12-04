from pathlib import Path
import shutil

GRUPOS = {
    "Imagens": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"},
    "Documentos": {".pdf", ".doc", ".docx", ".txt", ".xlsx", ".csv", ".odt"},
    "Videos": {".mp4", ".mov", ".mkv", ".avi"},
    "Audios": {".mp3", ".wav", ".ogg", ".m4a"},
    "Compactados": {".zip", ".rar", ".7z", ".gz"},
}

def categoria(ext):
    for nome, extensoes in GRUPOS.items():
        if ext.lower() in extensoes:
            return nome
    return "Outros"

def nome_livre(destino):
    original = destino
    contador = 1
    while destino.exists():
        destino = original.with_name(f"{original.stem}_{contador}{original.suffix}")
        contador += 1
    return destino

def main():
    pasta = Path(input("Caminho da pasta: ").strip().strip('"')).expanduser()
    if not pasta.is_dir():
        print("Pasta nao encontrada.")
        return
    arquivos = [p for p in pasta.iterdir() if p.is_file()]
    if not arquivos:
        print("A pasta nao tem arquivos.")
        return
    print("Previa:")
    for arquivo in arquivos:
        print(f"  {arquivo.name} -> {categoria(arquivo.suffix)}")
    if input("Para mover, digite ORGANIZAR: ").strip() != "ORGANIZAR":
        print("Cancelado; nenhum arquivo foi movido.")
        return
    for arquivo in arquivos:
        destino_dir = pasta / categoria(arquivo.suffix)
        destino_dir.mkdir(exist_ok=True)
        destino = nome_livre(destino_dir / arquivo.name)
        shutil.move(str(arquivo), str(destino))
    print(f"{len(arquivos)} arquivo(s) organizado(s).")

if __name__ == "__main__":
    main()
