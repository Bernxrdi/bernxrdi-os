"""Resumo do canal em poucas linhas, pro /abrir: o que está em edição e o que espera ele.

Só lê (não cria pasta nem mexe em vídeo). Mesmas pastas do canal.py:
texto em marketing/youtube/episodios/<ep>, vídeo em ~/Movies/<o @ dele>/<ep> (o @ sai da linha
"**@ principal:**" de marketing/estrategia-conteudo.md, ou do _memoria/empresa.md).
Uso: python3 -I scripts/resumo-canal.py
"""
import re
import shutil
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EPISODIOS = RAIZ / "marketing" / "youtube" / "episodios"
ONDE_ESTA_O_ARROBA = (RAIZ / "marketing" / "estrategia-conteudo.md", RAIZ / "_memoria" / "empresa.md")
EXT_VIDEO = {".mov", ".mp4", ".m4v", ".hevc"}
RECENTE = 7 * 24 * 3600  # aprovado há menos de 7 dias ainda aparece


def pasta_de_video():
    """~/Movies/<o @ dele>/, ou None se o @ ainda não está em nenhum dos dois arquivos."""
    for arq in ONDE_ESTA_O_ARROBA:
        try:
            m = re.search(r"\*\*@ principal:\*\*[ \t]*@?([A-Za-z0-9._]+)", arq.read_text())
        except FileNotFoundError:
            continue
        if m:
            return Path.home() / "Movies" / m[1]
    return None


def arquivos(pasta, padrao="*"):
    return sorted(pasta.glob(padrao)) if pasta.is_dir() else []


def numero_versao(p):
    return int(p.stem[1:]) if p.stem[1:].isdigit() else 0


def main():
    episodios = [p for p in arquivos(EPISODIOS) if p.is_dir()]
    videos = pasta_de_video()
    if episodios and videos is None:
        print('Canal: falta o @ dele na linha "**@ principal:**" de marketing/estrategia-conteudo.md; é por ele '
              "que a pasta de vídeo ~/Movies/<o @>/ se acha.")
        return
    grupos = {"esperando você assistir": [], "editando": [], "aprovado, falta o pós": [],
              "falta multiplicar": [], "aprovado, pronto pra postar": []}
    for texto in episodios:
        ep, video = texto.name, videos / texto.name
        nome = ep[11:] or ep
        reel = (texto / "legenda.md").exists() or (texto / "trechos.json").exists()
        brutos = [p for p in arquivos(video / "bruto") if p.suffix.lower() in EXT_VIDEO]
        versoes = sorted(arquivos(video / "editado", "v*.mp4"), key=numero_versao)
        if brutos:
            if versoes:
                grupos["esperando você assistir"].append(f"{nome} ({versoes[-1].stem})")
            else:
                grupos["editando"].append(nome)
        elif versoes:
            if reel:
                if time.time() - versoes[-1].stat().st_mtime < RECENTE:
                    grupos["aprovado, pronto pra postar"].append(f"{nome} ({versoes[-1].stem})")
            elif not (texto / "titulos.md").exists():
                grupos["aprovado, falta o pós"].append(nome)
            elif not arquivos(video / "cortes-instagram", "corte-*.mp4"):
                grupos["falta multiplicar"].append(nome)

    abertos = sum(len(v) for v in grupos.values())
    if not abertos:
        print("Canal: nada em edição. Gravou? Manda por AirDrop e chama o /editar-episodio.")
        return
    partes = [f"{titulo}: {', '.join(nomes)}" for titulo, nomes in grupos.items() if nomes]
    print(f"Canal: {abertos} {'episódio aberto' if abertos == 1 else 'episódios abertos'}. " + "; ".join(partes) + ".")
    livre = shutil.disk_usage(str(Path.home())).free / 1e9
    if livre < 20:
        print(f"Disco: só {livre:.0f} GB livres no Mac.")


if __name__ == "__main__":
    main()
