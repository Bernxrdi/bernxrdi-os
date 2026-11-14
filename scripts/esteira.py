#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///
"""A esteira de conteúdo e criativos: o robô da noite (marketing/esteira.md). Sem IA nenhuma.

Uso: uv run scripts/esteira.py <comando>
  noite        o que o LaunchAgent chama de madrugada (e quando o Mac acorda, se dormiu na hora)
  estado       as linhas da esteira pro /abrir e o /semana; a segunda linha ("Pra esta sessão")
               diz o que a sessão dispara em segundo plano (o lote de criativos do domingo, as fichas)
  instalar     liga o robô (todo dia às 2h30)
  desinstalar  desliga
  sexta        só a coleta dos anúncios dos concorrentes, pro lote de criativos do fim de semana
  instalar-sexta     liga essa coleta (toda sexta às 19h; se o Mac estiver dormindo, roda quando acordar)
  desinstalar-sexta  desliga
  domingo      com lote de criativos devido, abre o VS Code com o /abrir pronto na caixa do Claude (o Enter é dele)
  instalar-domingo     liga esse disparo (todo domingo às 6h; se o Mac estiver dormindo, roda quando acordar)
  desinstalar-domingo  desliga
O sexta e o domingo também se ligam e desligam pelo scripts/robos.sh (o mesmo agendamento, o mesmo rótulo).

Percorre os produtos que existirem em projetos/infoprodutos/: a coleta de anúncios vale pra quem tem
marketing/concorrentes.md, o lote de criativos pra quem tem marketing/criativos-ativos.md, e o estudo
de perfis pra marca pessoal (identidade/perfis-referencia.md) e pra cada produto que tiver a dele.

O robô só roda script: o banco de referências (coleta e medidas), os perfis de referência uma vez
por semana e, na madrugada de domingo, os anúncios dos concorrentes. Tudo que precisa de IA (ler as
fichas, a rodada de criativos) acontece na sessão, com ele: o /abrir de domingo dispara em segundo
plano (robô não usa IA: nenhuma chave de API). Escreve só o próprio diário
(_memoria/diario/AAAA-MM-DD-esteira.md) e as áreas de trabalho da esteira (CLAUDE.md, "Robô e recall").
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import plistlib
import re
import shutil
import subprocess
import time
import urllib.parse
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DADOS = Path.home() / ".local/share/esteira"
ESTADO = DADOS / "estado.json"
LOG = DADOS / "esteira.log"
ROTULO = "com.sistema.esteira-noite"
ROTULO_SEXTA = "com.sistema.esteira-sexta"      # os mesmos rótulos do scripts/robos.sh
ROTULO_DOMINGO = "com.sistema.esteira-domingo"
BIN = Path.home() / ".local/bin"
PATH = f"{BIN}:/usr/bin:/bin:/usr/sbin:/sbin"

BANCO = RAIZ / "marketing/referencias/banco.md"
FILA = RAIZ / "marketing/fila.md"
PRODUTOS = RAIZ / "projetos/infoprodutos"
DIAS_PERFIS = 7
DOMINGO = 7  # o dia do /semana
SEXTA = 5


def listas_de_perfis() -> dict[str, tuple[Path, Path]]:
    """marca: (lista de perfis, onde o estudo da semana fica). A marca pessoal e cada produto que tiver lista."""
    listas = {"marca pessoal": (RAIZ / "identidade/perfis-referencia.md", RAIZ / "identidade/referencias")}
    for lista in sorted(PRODUTOS.glob("*/identidade/perfis-referencia.md")):
        produto = lista.parents[1]
        listas[produto.name] = (lista, produto / "identidade/referencias")
    return listas


def arquivos_de_criativos() -> list[Path]:
    """O criativos-ativos.md de cada produto que tem lote de criativos."""
    return sorted(PRODUTOS.glob("*/marketing/criativos-ativos.md"))


def agora() -> dt.datetime:
    return dt.datetime.now().astimezone()


def ler_json(caminho: Path, padrao):
    try:
        return json.loads(caminho.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return padrao


def gravar_estado(estado: dict) -> None:
    DADOS.mkdir(parents=True, exist_ok=True)
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=1))


def log(texto: str) -> None:
    DADOS.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(f"{agora():%Y-%m-%d %H:%M} {texto}\n")


def diario(linhas: list[str]) -> None:
    """O diário da esteira (origem 'esteira'), sempre acrescentando."""
    if not linhas:
        return
    hoje = agora().date().isoformat()
    arq = RAIZ / "_memoria/diario" / f"{hoje}-esteira.md"
    arq.parent.mkdir(parents=True, exist_ok=True)
    novo = not arq.exists()
    with arq.open("a") as f:
        if novo:
            f.write(f"# {hoje} · esteira (robô da noite)\n\n")
        f.write(f"## {agora():%H:%M}\n" + "".join(f"- {l}\n" for l in linhas) + "\n")


def python(script: str, *args, timeout: int = 3600) -> list[str]:
    """Roda um script da pasta scripts/ com o python do sistema (o que tem o PIL)."""
    r = subprocess.run(["python3", str(RAIZ / "scripts" / script), *map(str, args)], capture_output=True, text=True,
                       cwd=RAIZ, timeout=timeout, env={**os.environ, "PATH": PATH})
    saida = [l for l in (r.stdout + ("\n" + r.stderr if r.returncode else "")).splitlines() if l.strip()]
    return saida[-12:]


def ultimo_domingo(hoje: dt.date) -> dt.date:
    return hoje - dt.timedelta(days=(hoje.isoweekday() - DOMINGO) % 7)


# ---------------------------------------------------------------- o que olhar

def banco_a_analisar() -> tuple[int, int]:
    if not BANCO.exists():
        return 0, 0
    linhas = [l for l in BANCO.read_text().splitlines() if re.match(r"^\|\s*\d+\s*\|", l)]
    return len(linhas), sum(1 for l in linhas if "| a analisar |" in l)


def fichas_a_analisar() -> int:
    return sum(1 for f in PRODUTOS.glob("*/pesquisa/anuncios/fichas/*.md") if "estado: a analisar" in f.read_text())


def rodadas(criativos: Path) -> list[dict]:
    if not criativos.exists():
        return []
    texto = criativos.read_text().split("## As rodadas", 1)[-1]
    saida = []
    for l in texto.splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) >= 5 and c[0].isdigit():
            saida.append({"n": int(c[0]), "data": c[1], "angulo": c[2], "pasta": c[3].strip("`"), "estado": c[4]})
    return saida


def data_br(texto: str) -> dt.date | None:
    try:
        return dt.datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        return None


def rodada_devida(criativos: Path, hoje: dt.date) -> str:
    """O lote de criativos de um produto é semanal e só no domingo, o dia do /semana: devido se ainda não
    saiu um desde o último domingo. Lote parado no meio vem antes de qualquer novo."""
    if not criativos.exists() or hoje.isoweekday() != DOMINGO:
        return ""
    produto = criativos.parents[1].name
    rs = rodadas(criativos)
    if parada := next((r for r in rs if r["estado"].startswith(("parada", "produzindo"))), None):
        return f"retomar o lote de criativos de {produto} (rodada {parada['n']}, {parada['angulo']})"
    domingo = ultimo_domingo(hoje)
    if any((d := data_br(r["data"])) and d >= domingo for r in rs):
        return ""
    return f"o lote de criativos da semana de {produto} (projetos/infoprodutos/{produto})"


def rodadas_devidas(hoje: dt.date) -> list[str]:
    return [r for c in arquivos_de_criativos() if (r := rodada_devida(c, hoje))]


def pra_aprovar_na_fila() -> list[str]:
    if not FILA.exists():
        return []
    return [l.split("|")[1].strip() for l in FILA.read_text().splitlines()
            if l.startswith("|") and "pra aprovar" in l and not l.startswith("| peça")]


# ---------------------------------------------------------------- comandos

def noite(_: argparse.Namespace) -> None:
    estado = ler_json(ESTADO, {})
    hoje = agora().date()
    feito = []

    # 1. Banco de referências: o que chegou no grupo
    saida = python("banco-referencias.py", "coletar", "--limite", "15")
    novas = [l for l in saida if l.startswith("#")]
    if novas:
        feito.append(f"banco: {len(novas)} referência(s) nova(s) · " + "; ".join(l.split(" → ")[0] for l in novas))
    elif saida and "nada novo" not in saida[-1]:
        feito.append("banco: " + saida[-1])

    # 2. Perfis de referência, uma vez por semana
    for marca, (lista, destino) in listas_de_perfis().items():
        if not lista.exists() or not re.search(r"^\|\s*@", lista.read_text(), re.M):
            continue
        ultimo = estado.get("perfis", {}).get(marca)
        if ultimo and (hoje - dt.date.fromisoformat(ultimo)).days < DIAS_PERFIS:
            continue
        pasta = destino / f"instagram-{hoje.isoformat()}"
        python("perfis-instagram.py", "--lista", lista, "--pasta", pasta, "--posts", "24", timeout=3 * 3600)
        estado.setdefault("perfis", {})[marca] = hoje.isoformat()
        feito.append(f"perfis de referência ({marca}): {pasta.relative_to(RAIZ)} · o estudo é do /branding")

    # 3. Anúncios dos concorrentes e do assunto, na madrugada de domingo (ou se passou uma semana)
    for lista in sorted(PRODUTOS.glob("*/marketing/concorrentes.md")):
        produto = lista.parents[1]
        ultimo = estado.get("anuncios", {}).get(produto.name)
        if ultimo == hoje.isoformat():
            continue
        if hoje.isoweekday() != DOMINGO and ultimo and (hoje - dt.date.fromisoformat(ultimo)).days < 7:
            continue
        saida = python("concorrentes.py", "--base", produto, timeout=2 * 3600)
        estado.setdefault("anuncios", {})[produto.name] = hoje.isoformat()
        resumo = next((l for l in saida if l.startswith("banco:")), saida[-1] if saida else "sem saída")
        feito.append(f"anúncios dos concorrentes ({produto.name}): {resumo}")

    estado["ultima_noite"] = agora().isoformat(timespec="minutes")
    gravar_estado(estado)
    diario(feito)
    log(" · ".join(feito) or "nada novo")
    print("\n".join(feito) or "nada novo")


def sexta(_: argparse.Namespace) -> None:
    """Só a coleta dos anúncios, de cada produto com marketing/concorrentes.md (o resto da noite fica no `noite`)."""
    estado = ler_json(ESTADO, {})
    hoje = agora().date()
    feito = []
    for lista in sorted(PRODUTOS.glob("*/marketing/concorrentes.md")):
        produto = lista.parents[1]
        saida = python("concorrentes.py", "--base", produto, timeout=2 * 3600)
        resumo = next((l for l in saida if l.startswith("banco:")), None)
        if resumo:
            estado.setdefault("anuncios", {})[produto.name] = hoje.isoformat()
        feito.append(f"anúncios da sexta ({produto.name}): " + (resumo or "falhou · " + (saida[-1] if saida else "sem saída")))
    gravar_estado(estado)
    diario(feito)
    log(" · ".join(feito) or "nada novo")
    print("\n".join(feito) or "nada novo")


def domingo(_: argparse.Namespace) -> None:
    """Deixa o /abrir pronto na caixa do Claude. Robô não usa IA: quem dá o Enter é ele."""
    if not rodadas_devidas(agora().date()):
        log("domingo: nenhum lote devido")
        return
    subprocess.run(["open", "-a", "Visual Studio Code", str(RAIZ)])
    time.sleep(8)
    subprocess.run(["open", "vscode://anthropic.claude-code/open?prompt=" + urllib.parse.quote("/abrir")])
    subprocess.run(["osascript", "-e", 'display notification "Dá Enter no /abrir e deixa o Mac na tomada." '
                                       'with title "Lote de criativos"'])
    log("domingo: /abrir pronto no VS Code")


def mostrar_estado(_: argparse.Namespace) -> None:
    estado = ler_json(ESTADO, {})
    hoje = agora().date()
    total, a_ler = banco_a_analisar()
    partes = [f"banco {total} referências" + (f" ({a_ler} a ler)" if a_ler else "")]
    for produto in sorted(PRODUTOS.glob("*/pesquisa/anuncios/banco.json")):
        r = subprocess.run(["python3", str(RAIZ / "scripts/concorrentes.py"), "--base", str(produto.parents[2]), "--estado"],
                           capture_output=True, text=True, env={**os.environ, "PATH": PATH})
        if r.stdout.strip():
            partes.append(f"{produto.parents[2].name}: {r.stdout.strip()}")
    for criativos in arquivos_de_criativos():
        if rs := rodadas(criativos):
            partes.append(f"criativos de {criativos.parents[1].name}: rodada {rs[-1]['n']} ({rs[-1]['angulo']}) "
                          f"{rs[-1]['estado']}")
    fila = pra_aprovar_na_fila()
    partes.append(f"{len(fila)} pra aprovar na fila" + (f": {', '.join(fila[:3])}" if fila else ""))
    ultima = estado.get("ultima_noite")
    partes.append(f"robô rodou {dt.datetime.fromisoformat(ultima):%d/%m %H:%M}" if ultima else "robô ainda não rodou")
    print("Esteira: " + " · ".join(partes))

    # O que a sessão dispara em segundo plano (é IA: acontece com ele, nunca no robô)
    sessao = []
    if fichas := fichas_a_analisar():
        sessao.append(f"ler {fichas} fichas de anúncio")
    sessao += rodadas_devidas(hoje)
    if sessao:
        print("Pra esta sessão: " + " · ".join(sessao))


def plist_de(rotulo: str) -> Path:
    return Path.home() / f"Library/LaunchAgents/{rotulo}.plist"


def ligar(rotulo: str, comando: str, quando: dict) -> Path:
    uv = shutil.which("uv") or str(BIN / "uv")
    plist = plist_de(rotulo)
    logs = Path.home() / ".local/share" / rotulo.removeprefix("com.sistema.")  # o mesmo lugar do scripts/robos.sh
    logs.mkdir(parents=True, exist_ok=True)
    plist.parent.mkdir(parents=True, exist_ok=True)
    with plist.open("wb") as f:
        plistlib.dump({
            "Label": rotulo,
            "ProgramArguments": [uv, "run", "--quiet", "--script", str(Path(__file__).resolve()), comando],
            "StartCalendarInterval": quando,
            "WorkingDirectory": str(RAIZ),
            "EnvironmentVariables": {"PATH": PATH, "HOME": str(Path.home())},
            "StandardOutPath": str(logs / "launchd.log"),
            "StandardErrorPath": str(logs / "launchd.log"),
        }, f)
    dominio = f"gui/{os.getuid()}"
    subprocess.run(["launchctl", "bootout", f"{dominio}/{rotulo}"], capture_output=True)
    subprocess.run(["launchctl", "bootstrap", dominio, str(plist)], check=True)
    return plist


def desligar(rotulo: str) -> None:
    subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{rotulo}"], capture_output=True)
    plist_de(rotulo).unlink(missing_ok=True)
    print("desligado")


def instalar(_: argparse.Namespace) -> None:
    plist = ligar(ROTULO, "noite", {"Hour": 2, "Minute": 30})
    print(f"ligado: todo dia às 2h30 (se o Mac estiver dormindo, roda quando acordar) · {plist}")


def desinstalar(_: argparse.Namespace) -> None:
    desligar(ROTULO)


def instalar_sexta(_: argparse.Namespace) -> None:
    plist = ligar(ROTULO_SEXTA, "sexta", {"Weekday": SEXTA, "Hour": 19, "Minute": 0})
    print(f"ligado: toda sexta às 19h (se o Mac estiver dormindo, roda quando acordar) · {plist}")


def desinstalar_sexta(_: argparse.Namespace) -> None:
    desligar(ROTULO_SEXTA)


def instalar_domingo(_: argparse.Namespace) -> None:
    plist = ligar(ROTULO_DOMINGO, "domingo", {"Weekday": DOMINGO, "Hour": 6, "Minute": 0})
    print(f"ligado: todo domingo às 6h (se o Mac estiver dormindo, roda quando acordar) · {plist}")


def desinstalar_domingo(_: argparse.Namespace) -> None:
    desligar(ROTULO_DOMINGO)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="comando", required=True)
    sub.add_parser("noite", help="a rodada da madrugada (só script)").set_defaults(funcao=noite)
    sub.add_parser("estado", help="as linhas pro /abrir").set_defaults(funcao=mostrar_estado)
    sub.add_parser("instalar", help="liga o robô").set_defaults(funcao=instalar)
    sub.add_parser("desinstalar", help="desliga o robô").set_defaults(funcao=desinstalar)
    sub.add_parser("sexta", help="só a coleta dos anúncios").set_defaults(funcao=sexta)
    sub.add_parser("instalar-sexta", help="liga a coleta da sexta").set_defaults(funcao=instalar_sexta)
    sub.add_parser("desinstalar-sexta", help="desliga a coleta da sexta").set_defaults(funcao=desinstalar_sexta)
    sub.add_parser("domingo", help="deixa o /abrir pronto no VS Code").set_defaults(funcao=domingo)
    sub.add_parser("instalar-domingo", help="liga o disparo de domingo").set_defaults(funcao=instalar_domingo)
    sub.add_parser("desinstalar-domingo", help="desliga o disparo de domingo").set_defaults(funcao=desinstalar_domingo)
    a = ap.parse_args()
    a.funcao(a)


if __name__ == "__main__":
    main()
