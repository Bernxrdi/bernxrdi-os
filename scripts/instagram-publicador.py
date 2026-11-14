#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pillow"]
# ///
"""Publica e agenda posts e stories no Instagram pela API oficial da Meta (Instagram API com login do
Instagram). Sem intermediário, sem IA, de graça. Quem prepara a leva e a agenda é a sessão com ele; este
robô só publica na hora marcada. Serve pra qualquer conta ligada (o processo padrão é o /publicar-instagram).

Uso:
  python3 scripts/instagram-publicador.py --ligar <conta> --pasta <pasta do Instagram da conta>
  python3 scripts/instagram-publicador.py --colar-token <conta>          # lê o token da área de transferência
  python3 scripts/instagram-publicador.py --checar [--conta X]
  python3 scripts/instagram-publicador.py --programar <pasta da leva> [--conta X]   # confere a agenda.json e põe na fila
  python3 scripts/instagram-publicador.py --fila [--conta X]             # o que está agendado, publicado, com erro
  python3 scripts/instagram-publicador.py --rodar [--seco]               # publica o que venceu, em todas as contas (o launchd chama a cada 10 min)
  python3 scripts/instagram-publicador.py --agora <id> [--seco]          # publica um item já, fora da hora
  python3 scripts/instagram-publicador.py --pausar <id> | --retomar <id> [--quando 2026-10-21T19:00:00-03:00]
  python3 scripts/instagram-publicador.py --instalar | --desinstalar     # liga ou desliga o agendamento no Mac
                                                                         # (o mesmo que scripts/robos.sh ligar|desligar instagram-publicador)

Onde mora cada coisa:
  ~/.local/share/instagram-publicador/contas/<conta>.json   token, id, pasta da conta, validade (fora de qualquer git)
  ~/.local/share/instagram-publicador/supabase.json         onde as imagens ficam públicas por alguns minutos
  ~/.local/share/instagram-publicador/log.txt
  <pasta do Instagram da conta>/fila-publicacao.json        a fila (a área de trabalho deste robô)

O que segura a conta longe de restrição: teto de publicações por dia, um minuto entre uma e outra, item muito
atrasado não sai sozinho, e a conta para por um dia se a Meta reclamar de limite ou bloqueio.

O que a Meta não deixa automatizar: destaque, sticker de link, editar o perfil, fixar post. Quando um
desses é a próxima ação, o robô deixa um recado em _memoria/recados/ pra ele fazer no celular.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True

RAIZ = Path(__file__).resolve().parent.parent
CASA = Path.home() / ".local" / "share" / "instagram-publicador"
CONTAS = CASA / "contas"
LOG = CASA / "log.txt"
TRAVA = CASA / "rodando.trava"
ROTULO = "com.sistema.instagram-publicador"  # o mesmo do scripts/robos.sh
PLIST = Path.home() / "Library" / "LaunchAgents" / f"{ROTULO}.plist"
FUSO = dt.timezone(dt.timedelta(hours=-3))  # Brasília (sem horário de verão desde 2019)

API = "https://graph.instagram.com"
TENTATIVAS = 3
RENOVAR_COM_DIAS = 10

# o padrão da casa pra conta não tomar restrição (o porquê de cada um está no /publicar-instagram)
TETO_24H = 25        # publicações por conta em 24 h; a Meta deixa mais, a casa não passa disso
ESPACO_S = 60        # entre duas publicações seguidas da mesma conta
ATRASO_MAX_H = 6     # passou disso da hora marcada, não sai sozinho: fica "atrasado" esperando a sessão
FREIO_H = 24         # a Meta reclamou de limite ou bloqueio: a conta para por um dia
LEGENDA_MAX = 2200
HASHTAGS_MAX = 5


# ---------------------------------------------------------------- utilidades

def agora() -> dt.datetime:
    return dt.datetime.now(FUSO)


def log(msg: str) -> None:
    CASA.mkdir(parents=True, exist_ok=True)
    linha = f"{agora():%Y-%m-%d %H:%M:%S} {msg}"
    with LOG.open("a") as f:
        f.write(linha + "\n")
    print(linha)


def ler_json(p: Path, padrao=None):
    try:
        return json.loads(p.read_text())
    except FileNotFoundError:
        return padrao


def gravar_json(p: Path, dado) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(dado, ensure_ascii=False, indent=2) + "\n")
    if CASA in p.parents:  # o que mora na casa do robô tem token ou chave: só o dono lê
        tmp.chmod(0o600)
    tmp.replace(p)


def recado(conta: str, nome: str, texto: str) -> None:
    pasta = RAIZ / "_memoria" / "recados"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / f"{agora():%Y-%m-%d}-instagram-{conta}-{nome}.md").write_text(texto.strip() + "\n")


def diario(conta: str, texto: str) -> None:
    p = RAIZ / "_memoria" / "diario" / f"{agora():%Y-%m-%d}-publicador.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    novo = not p.exists()
    with p.open("a") as f:
        if novo:
            f.write(f"# {agora():%Y-%m-%d} · publicador do Instagram (robô)\n\n")
        f.write(f"- {agora():%H:%M} @{conta} {texto}\n")


class ErroMeta(RuntimeError):
    def __init__(self, status: int, url: str, msg: str, codigo=None, sub=None):
        self.status, self.url, self.codigo, self.sub = status, url, codigo, sub
        extra = f" [código {codigo}{'/' + str(sub) if sub else ''}]" if codigo else ""
        super().__init__(f"HTTP {status}{extra}: {msg[:300]}")

    def freio(self) -> bool:
        """A Meta pedindo pra parar: limite de chamadas, limite de posts em 24 h ou bloqueio temporário."""
        if not self.url.startswith(API):
            return False
        return self.status == 429 or self.codigo in (4, 17, 32, 368, 613) or self.sub == 2207042


def http(metodo: str, url: str, dados: dict | None = None, corpo: bytes | None = None,
         cab: dict | None = None, tempo: int = 60) -> dict:
    cab = dict(cab or {})
    if dados is not None:
        corpo = urllib.parse.urlencode(dados).encode()
        cab.setdefault("Content-Type", "application/x-www-form-urlencoded")
    req = urllib.request.Request(url, data=corpo, method=metodo, headers=cab)
    try:
        with urllib.request.urlopen(req, timeout=tempo) as r:
            txt = r.read().decode() or "{}"
    except urllib.error.HTTPError as e:
        txt = e.read().decode(errors="replace")
        try:
            erro = json.loads(txt).get("error", txt)
        except json.JSONDecodeError:
            erro = txt
        if isinstance(erro, dict):
            raise ErroMeta(e.code, url, erro.get("message", str(erro)), erro.get("code"),
                           erro.get("error_subcode")) from None
        raise ErroMeta(e.code, url, str(erro)) from None
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        return {"bruto": txt}


# ---------------------------------------------------------------- contas e token

def contas() -> list[str]:
    return sorted(p.stem for p in CONTAS.glob("*.json"))


def escolher(conta: str | None) -> str:
    ligadas = contas()
    if conta:
        if conta not in ligadas:
            raise SystemExit(f"a conta {conta} não está ligada (ligadas: {', '.join(ligadas) or 'nenhuma'})")
        return conta
    if len(ligadas) == 1:
        return ligadas[0]
    raise SystemExit(f"diz qual conta com --conta ({', '.join(ligadas) or 'nenhuma ligada ainda'})")


def conta_da_pasta(pasta: Path) -> str | None:
    """A conta dona da pasta da leva (a leva mora dentro da pasta do Instagram da conta)."""
    for c in contas():
        rel = (ler_json(arq_conta(c), {}) or {}).get("pasta")
        if rel and (RAIZ / rel).resolve() in [pasta, *pasta.parents]:
            return c
    return None


def arq_conta(conta: str) -> Path:
    return CONTAS / f"{conta}.json"


def pasta_conta(conta: str) -> Path:
    rel = (ler_json(arq_conta(conta), {}) or {}).get("pasta")
    if not rel:
        raise SystemExit(f"a conta {conta} não diz a pasta dela: --ligar {conta} --pasta <pasta>")
    return RAIZ / rel


def conta_cfg(conta: str) -> dict:
    cfg = ler_json(arq_conta(conta))
    if not cfg or not cfg.get("token") or "COLE" in str(cfg.get("token")):
        raise SystemExit(f"falta o token da conta {conta}: copia no painel da Meta e roda --colar-token {conta}")
    if not cfg.get("ig_user_id"):  # conta recém-ligada: o id vem do próprio token
        me = ig(cfg, "GET", "me", {"fields": "user_id,username"})
        cfg.update(ig_user_id=str(me["user_id"]), usuario=me.get("username"))
        gravar_json(arq_conta(conta), cfg)
    return cfg


def base(cfg: dict) -> str:
    v = cfg.get("versao")
    return f"{API}/{v}" if v else API


def ig(cfg: dict, metodo: str, caminho: str, dados: dict | None = None) -> dict:
    dados = dict(dados or {})
    dados["access_token"] = cfg["token"]
    url = f"{base(cfg)}/{caminho.lstrip('/')}"
    if metodo == "GET":
        return http("GET", url + "?" + urllib.parse.urlencode(dados))
    return http(metodo, url, dados=dados)


def renovar_se_preciso(conta: str, cfg: dict, forcar: bool = False) -> dict:
    exp = cfg.get("expira")
    if not exp:  # token recém-gerado no painel: vale 60 dias e só pode ser renovado depois de 24 h
        cfg["expira"] = (agora() + dt.timedelta(days=59)).isoformat(timespec="seconds")
        gravar_json(arq_conta(conta), cfg)
        return cfg
    falta = (dt.datetime.fromisoformat(exp) - agora()).days
    if not forcar and exp and falta > RENOVAR_COM_DIAS:
        return cfg
    try:
        r = http("GET", f"{API}/refresh_access_token?" + urllib.parse.urlencode(
            {"grant_type": "ig_refresh_token", "access_token": cfg["token"]}))
        cfg["token"] = r["access_token"]
        cfg["expira"] = (agora() + dt.timedelta(seconds=int(r.get("expires_in", 5184000)))).isoformat(timespec="seconds")
        cfg["renovado"] = agora().isoformat(timespec="seconds")
        gravar_json(arq_conta(conta), cfg)
        log(f"token de {conta} renovado até {cfg['expira'][:10]}")
    except Exception as e:  # noqa: BLE001
        log(f"não renovou o token de {conta}: {e}")
        if falta <= 3:
            recado(conta, "token", f"""# O token do Instagram (@{conta}) vence em {falta} dia(s)

O publicador tentou renovar sozinho e não conseguiu ({e}).
Gerar um token novo no painel da Meta (developers.facebook.com > o app > Instagram > Gerar token), copiar e,
na sessão, rodar `python3 scripts/instagram-publicador.py --colar-token {conta}`. Sem isso, a fila para.""")
    return cfg


def ligar(conta: str, pasta: str) -> None:
    """Prepara uma conta nova: o arquivo do token (fora do git) e a pasta do Instagram dela no workspace."""
    if not re.fullmatch(r"[a-z0-9_.]+", conta):
        raise SystemExit("o nome da conta é o @ dela, sem o @ (ex.: minhamarca)")
    destino = (RAIZ / pasta).resolve()
    if RAIZ not in destino.parents:
        raise SystemExit("a pasta da conta tem que ficar dentro do workspace")
    cfg = ler_json(arq_conta(conta), {}) or {}
    cfg["pasta"] = str(destino.relative_to(RAIZ))
    cfg.setdefault("token", "COLE_O_TOKEN")
    gravar_json(arq_conta(conta), cfg)
    destino.mkdir(parents=True, exist_ok=True)
    print(f"conta {conta} ligada na pasta {cfg['pasta']}")
    if "COLE" in cfg["token"]:
        print(f"falta o token: copia no painel da Meta e roda --colar-token {conta}")


def colar_token(conta: str) -> None:
    """Guarda o token que está na área de transferência, sem mostrar, e confere com a Meta de quem ele é."""
    cfg = ler_json(arq_conta(conta))
    if cfg is None:
        raise SystemExit(f"primeiro --ligar {conta} --pasta <pasta>")
    tok = subprocess.run(["pbpaste"], capture_output=True, text=True).stdout.strip()
    if len(tok) < 50 or any(c.isspace() for c in tok):
        raise SystemExit("a área de transferência não tem um token: copia no painel da Meta e roda de novo")
    novo = {k: v for k, v in cfg.items() if k not in ("ig_user_id", "usuario", "expira", "renovado", "freio_ate")}
    novo["token"] = tok
    me = ig(novo, "GET", "me", {"fields": "user_id,username,account_type"})
    if me.get("username") and me["username"] != conta:
        raise SystemExit(f"esse token é do @{me['username']}, não do @{conta}: nada foi salvo")
    novo.update(ig_user_id=str(me["user_id"]), usuario=me.get("username"))
    gravar_json(arq_conta(conta), novo)
    subprocess.run(["pbcopy"], input="", text=True)  # o token não fica dando sopa na área de transferência
    print(f"token salvo: @{me.get('username')} ({me.get('account_type')}), id {novo['ig_user_id']}")


# ---------------------------------------------------------------- imagens públicas (Supabase Storage)

def supa(cfg: dict | None = None) -> dict:
    # a conta pode ter o próprio Supabase ("supabase" no arquivo dela); senão, vale o da casa
    s = dict((cfg or {}).get("supabase") or ler_json(CASA / "supabase.json") or {})
    if not s.get("url") or not s.get("service_key") or "COLE" in s.get("service_key", ""):
        raise SystemExit(f"falta dizer onde as imagens ficam públicas por alguns minutos: {CASA / 'supabase.json'} "
                         'com {"url": "https://<projeto>.supabase.co", "service_key": "<chave secreta>"} '
                         "(o passo a passo está no /publicar-instagram, referencias/ligar-conta.md, \"As imagens\")")
    s.setdefault("bucket", "instagram")
    return s


def supa_cab(s: dict, extra: dict | None = None) -> dict:
    k = s["service_key"]
    # chave nova (sb_secret_...) vai só no apikey; a antiga (service_role, um JWT) vai nos dois
    c = {"apikey": k} if k.startswith("sb_secret_") else {"Authorization": f"Bearer {k}", "apikey": k}
    c.update(extra or {})
    return c


def garantir_bucket(s: dict) -> None:
    try:
        http("GET", f"{s['url']}/storage/v1/bucket/{s['bucket']}", cab=supa_cab(s))
    except RuntimeError:
        http("POST", f"{s['url']}/storage/v1/bucket", corpo=json.dumps(
            {"id": s["bucket"], "name": s["bucket"], "public": True}).encode(),
            cab=supa_cab(s, {"Content-Type": "application/json"}))
        log(f"bucket público {s['bucket']} criado")


def subir(s: dict, local: Path, destino: str) -> str:
    http("POST", f"{s['url']}/storage/v1/object/{s['bucket']}/{destino}", corpo=local.read_bytes(),
         cab=supa_cab(s, {"Content-Type": "image/jpeg", "x-upsert": "true"}))
    return f"{s['url']}/storage/v1/object/public/{s['bucket']}/{destino}"


def apagar(s: dict, destinos: list[str]) -> None:
    if destinos:
        try:
            http("DELETE", f"{s['url']}/storage/v1/object/{s['bucket']}", corpo=json.dumps(
                {"prefixes": destinos}).encode(), cab=supa_cab(s, {"Content-Type": "application/json"}))
        except RuntimeError as e:
            log(f"não apagou as imagens temporárias ({e}); não atrapalha, só ocupa espaço")


def para_jpeg(img: Path, pasta: Path, n: int) -> Path:
    from PIL import Image  # o Instagram só aceita JPEG pela API
    im = Image.open(img).convert("RGB")
    out = pasta / f"{n:02d}.jpg"
    im.save(out, "JPEG", quality=93, optimize=True, progressive=True)
    return out


# ---------------------------------------------------------------- fila

def caminho_fila(conta: str) -> Path:
    return pasta_conta(conta) / "fila-publicacao.json"


def ler_fila(conta: str) -> list[dict]:
    return ler_json(caminho_fila(conta), [])


def conferir_item(pasta: Path, it: dict) -> list[str]:
    """O que faria a Meta recusar (e o robô insistir) antes de o item entrar na fila."""
    from PIL import Image
    tipo, probs = it.get("tipo"), []
    if tipo not in ("post", "story", "carrossel"):
        return [f"tipo {tipo!r}: o robô publica post, story e carrossel"]
    try:
        q = dt.datetime.fromisoformat(it["quando"])
        if q.tzinfo is None:
            probs.append("quando sem fuso (ex.: 2026-10-21T19:00:00-03:00)")
        elif agora() - q > dt.timedelta(hours=ATRASO_MAX_H):
            probs.append(f"a hora marcada ({it['quando'][:16]}) já passou")
    except (KeyError, ValueError):
        probs.append("quando fora do formato (ex.: 2026-10-21T19:00:00-03:00)")
    arqs = it.get("arquivos") or []
    if tipo == "carrossel" and not 2 <= len(arqs) <= 10:
        probs.append(f"carrossel com {len(arqs)} imagens (vai de 2 a 10)")
    if tipo != "carrossel" and len(arqs) != 1:
        probs.append(f"{tipo} com {len(arqs)} imagens (é uma)")
    for a in arqs:
        p = pasta / a
        if not p.exists():
            probs.append(f"arquivo não existe: {a}")
            continue
        if p.suffix.lower() not in (".png", ".jpg", ".jpeg"):
            probs.append(f"{a}: só imagem png ou jpg (reel ainda não está no robô)")
            continue
        w, h = Image.open(p).size
        if tipo == "story" and abs(w / h - 9 / 16) > 0.01:
            probs.append(f"{a}: {w}x{h}, story é 9:16 (1080x1920)")
        if tipo != "story" and not 0.795 <= w / h <= 1.915:
            probs.append(f"{a}: {w}x{h}, feed vai de 4:5 (1080x1350) a 1.91:1")
    if it.get("legenda"):
        lp = pasta / it["legenda"]
        if not lp.exists():
            probs.append(f"legenda não existe: {it['legenda']}")
        else:
            txt = lp.read_text().strip()
            if len(txt) > LEGENDA_MAX:
                probs.append(f"legenda com {len(txt)} caracteres (máximo {LEGENDA_MAX})")
            tags = re.findall(r"#\w+", txt)
            if len(tags) > HASHTAGS_MAX:
                probs.append(f"legenda com {len(tags)} hashtags (a casa usa no máximo {HASHTAGS_MAX})")
    return probs


def programar(conta: str, pasta_leva: Path) -> None:
    agenda = ler_json(pasta_leva / "agenda.json")
    if not agenda:
        raise SystemExit(f"sem agenda.json em {pasta_leva}")
    pasta = pasta_conta(conta)
    fila = ler_fila(conta)
    ids = {i["id"] for i in fila}
    novos = [it for it in agenda["itens"] if it["id"] not in ids]
    erros = {it["id"]: p for it in novos if (p := conferir_item(pasta, it))}
    if erros:
        for i, ps in erros.items():
            for p in ps:
                print(f"{i}: {p}")
        raise SystemExit("nada entrou na fila: arruma o que está acima e programa de novo")
    por_dia: dict[str, int] = {}
    for it in fila + novos:
        if it.get("estado") in (None, "agendado"):
            dia = it["quando"][:10]
            por_dia[dia] = por_dia.get(dia, 0) + 1
    for dia, n in sorted(por_dia.items()):
        if n > TETO_24H:
            print(f"atenção: {n} itens em {dia}; o robô solta {TETO_24H} por 24 h e o resto sai depois")
    for it in novos:
        fila.append({**it, "estado": "agendado", "tentativas": 0, "erro": None,
                     "media_id": None, "link": None, "publicado_em": None})
    fila.sort(key=lambda i: i["quando"])
    gravar_json(caminho_fila(conta), fila)
    print(f"{len(novos)} item(ns) novo(s) na fila de {conta}; {len(fila)} no total")


def mostrar_fila(conta: str) -> None:
    for i in ler_fila(conta):
        q = dt.datetime.fromisoformat(i["quando"])
        extra = i.get("link") or i.get("erro") or ""
        print(f"{q:%d/%m %H:%M}  {i['estado']:<10} {i['tipo']:<9} {i['id']}  {extra}")


# ---------------------------------------------------------------- publicar

def esperar_pronto(cfg: dict, cid: str, limite: int = 300) -> None:
    fim = time.time() + limite
    while True:
        st = ig(cfg, "GET", cid, {"fields": "status_code"}).get("status_code", "FINISHED")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"o Instagram recusou a mídia ({st})")
        if time.time() > fim:
            raise RuntimeError("a mídia não ficou pronta a tempo")
        time.sleep(5)


def publicar(conta: str, item: dict, seco: bool) -> dict:
    pasta = pasta_conta(conta)
    legenda = (pasta / item["legenda"]).read_text().strip() if item.get("legenda") else None
    arquivos = [pasta / a for a in item["arquivos"]]
    tipo = item["tipo"]
    with tempfile.TemporaryDirectory() as tmp:
        jpgs = [para_jpeg(a, Path(tmp), n) for n, a in enumerate(arquivos, 1)]
        if seco:
            log(f"[seco] {conta} {tipo} {item['id']}: {len(jpgs)} imagem(ns) convertida(s)"
                + (f", legenda de {len(legenda)} caracteres" if legenda else ""))
            return {"media_id": "seco", "link": None}
        cfg = renovar_se_preciso(conta, conta_cfg(conta))
        uid = cfg["ig_user_id"]
        s = supa(cfg)
        garantir_bucket(s)
        chave = item["id"].replace("/", "_")
        destinos = [f"{conta}/{chave}/{j.name}" for j in jpgs]
        urls = [subir(s, j, d) for j, d in zip(jpgs, destinos)]
        try:
            if tipo == "post":
                cid = ig(cfg, "POST", f"{uid}/media", {"image_url": urls[0], "caption": legenda or ""})["id"]
            elif tipo == "story":
                cid = ig(cfg, "POST", f"{uid}/media", {"image_url": urls[0], "media_type": "STORIES"})["id"]
            elif tipo == "carrossel":
                filhos = []
                for u in urls:
                    f = ig(cfg, "POST", f"{uid}/media", {"image_url": u, "is_carousel_item": "true"})["id"]
                    esperar_pronto(cfg, f)
                    filhos.append(f)
                cid = ig(cfg, "POST", f"{uid}/media", {"media_type": "CAROUSEL", "children": ",".join(filhos),
                                                        "caption": legenda or ""})["id"]
            else:
                raise RuntimeError(f"tipo {tipo} ainda não é publicado pelo robô")
            esperar_pronto(cfg, cid)
            mid = ig(cfg, "POST", f"{uid}/media_publish", {"creation_id": cid})["id"]
            link = ig(cfg, "GET", mid, {"fields": "permalink"}).get("permalink")
        finally:
            apagar(s, destinos)
    return {"media_id": mid, "link": link}


def avisos_depois(conta: str, fila: list[dict], item: dict) -> None:
    """Recado do que só ele faz no celular (destaque, fixar), quando a última peça do grupo sobe."""
    grupo = item.get("grupo")
    if not grupo:
        return
    do_grupo = [i for i in fila if i.get("grupo") == grupo]
    if all(i["estado"] == "publicado" for i in do_grupo) and item.get("depois"):
        recado(conta, grupo, f"# Instagram (@{conta}): {item['depois']}\n\nOs itens do grupo \"{grupo}\" já subiram. "
                             f"Isso a Meta não deixa automatizar, então é no celular.")
        diario(conta, f"pediu no recado: {item['depois']}")


def publicadas_24h(fila: list[dict]) -> int:
    corte = agora() - dt.timedelta(hours=24)
    return sum(1 for i in fila if i.get("publicado_em") and dt.datetime.fromisoformat(i["publicado_em"]) > corte)


def uso_meta(conta: str) -> int:
    """Quantas publicações pela API a Meta contou nas últimas 24 h, de qualquer ferramenta."""
    try:
        cfg = conta_cfg(conta)
        d = ig(cfg, "GET", f"{cfg['ig_user_id']}/content_publishing_limit", {"fields": "quota_usage"}).get("data")
        return int((d or [{}])[0].get("quota_usage") or 0)
    except (Exception, SystemExit):  # noqa: BLE001 — sem a resposta da Meta, vale a conta da fila
        return 0


def esperar_espaco(fila: list[dict]) -> None:
    feitos = [dt.datetime.fromisoformat(i["publicado_em"]) for i in fila if i.get("publicado_em")]
    if feitos:
        falta = ESPACO_S - (agora() - max(feitos)).total_seconds()
        if falta > 0:
            time.sleep(falta)
    TRAVA.touch()


def rodar_conta(conta: str, seco: bool, so_id: str | None = None) -> None:
    fila = ler_fila(conta)
    cfg = ler_json(arq_conta(conta), {}) or {}
    freio = cfg.get("freio_ate")
    if freio and dt.datetime.fromisoformat(freio) > agora():
        if so_id:
            print(f"a conta {conta} está parada até {freio[:16].replace('T', ' ')}: a Meta reclamou de limite")
        return
    atrasados, meta, nesta = [], None, 0
    for item in fila:
        if so_id:
            if item["id"] != so_id:
                continue
            if item["estado"] == "publicado":
                print(f"{so_id} já foi publicado: {item.get('link') or ''}")
                break
        else:
            if item["estado"] not in ("agendado", "erro", "publicando") or item["tentativas"] >= TENTATIVAS:
                continue
            quando = dt.datetime.fromisoformat(item["quando"])
            if quando > agora():
                continue
            if agora() - quando > dt.timedelta(hours=ATRASO_MAX_H):
                if seco:
                    log(f"[seco] {conta} {item['id']} está atrasado e não sairia sozinho")
                    continue
                item["estado"] = "atrasado"
                atrasados.append(item)
                continue
        if not seco:
            if meta is None:
                meta = uso_meta(conta)
            usadas = max(publicadas_24h(fila), meta + nesta)
            if usadas >= TETO_24H:
                log(f"{conta}: {usadas} publicações nas últimas 24 h, o teto da casa é {TETO_24H}; o resto espera")
                break
            esperar_espaco(fila)
        item["estado"] = "publicando"
        gravar_json(caminho_fila(conta), fila)
        try:
            r = publicar(conta, item, seco)
            if seco:
                item["estado"] = "agendado"
                continue
            item.update(estado="publicado", erro=None, publicado_em=agora().isoformat(timespec="seconds"), **r)
            nesta += 1
            log(f"publicado {conta} {item['tipo']} {item['id']} {r.get('link') or ''}")
            diario(conta, f"publicou {item['tipo']} {item['id']} {r.get('link') or ''}")
            avisos_depois(conta, fila, item)
        except SystemExit as e:
            item["estado"] = "agendado"
            log(str(e))
            break
        except Exception as e:  # noqa: BLE001
            if isinstance(e, ErroMeta) and e.freio():
                item["estado"] = "agendado"
                ate = agora() + dt.timedelta(hours=FREIO_H)
                cfg = ler_json(arq_conta(conta), {}) or {}
                cfg["freio_ate"] = ate.isoformat(timespec="seconds")
                gravar_json(arq_conta(conta), cfg)
                log(f"{conta}: a Meta pediu pra parar ({e}); conta parada até {ate:%d/%m %H:%M}")
                recado(conta, "freio", f"# O Instagram (@{conta}) pediu pra parar\n\n{e}\n\n"
                                       f"O publicador parou essa conta até {ate:%d/%m às %H:%M} e não tentou de novo. "
                                       f"Nada se perdeu: o que estava na fila sai depois disso. Se repetir, a sessão "
                                       f"espaça a próxima leva (menos itens por dia).")
                break
            item["tentativas"] += 1
            item.update(estado="erro", erro=str(e)[:300])
            log(f"erro em {conta} {item['id']} (tentativa {item['tentativas']}): {e}")
            if item["tentativas"] >= TENTATIVAS:
                recado(conta, "erro", f"# O publicador não conseguiu subir {item['id']} (@{conta})\n\n{e}\n\n"
                                      f"Tentou {TENTATIVAS} vezes e parou nesse item. Na sessão: "
                                      f"`python3 scripts/instagram-publicador.py --fila --conta {conta}` e "
                                      f"`--agora {item['id']}` depois de corrigir.")
        finally:
            gravar_json(caminho_fila(conta), fila)
    if atrasados:
        gravar_json(caminho_fila(conta), fila)
        lista = "\n".join(f"- {i['id']} ({i['tipo']}, era {i['quando'][:16].replace('T', ' ')})" for i in atrasados)
        log(f"{conta}: {len(atrasados)} item(ns) atrasado(s) seguraram")
        diario(conta, f"segurou {len(atrasados)} item(ns) atrasado(s) (mais de {ATRASO_MAX_H} h da hora marcada)")
        recado(conta, "atrasados", f"# Instagram (@{conta}): {len(atrasados)} item(ns) passaram da hora\n\n{lista}\n\n"
                                   f"O Mac ficou sem rodar o publicador na hora marcada, e mais de {ATRASO_MAX_H} h "
                                   f"depois o robô não solta sozinho (vários posts velhos de uma vez parecem robô). "
                                   f"Na sessão: remarcar (`--retomar <id> --quando <nova data>`), publicar já "
                                   f"(`--agora <id>`) ou pausar (`--pausar <id>`).")


def rodar(lista: list[str], seco: bool, so_id: str | None = None) -> None:
    CASA.mkdir(parents=True, exist_ok=True)
    if TRAVA.exists() and time.time() - TRAVA.stat().st_mtime < 1800:
        if so_id:
            print("o publicador já está rodando agora; tenta de novo em alguns minutos")
        return
    TRAVA.write_text(str(os.getpid()))
    try:
        for conta in lista:
            rodar_conta(conta, seco, so_id)
    finally:
        TRAVA.unlink(missing_ok=True)


# ---------------------------------------------------------------- conferência e agendamento no Mac

def checar(conta: str) -> None:
    ok = True
    try:
        cfg = conta_cfg(conta)
        me = ig(cfg, "GET", "me", {"fields": "user_id,username,account_type"})
        print(f"conta: @{me.get('username')} ({me.get('account_type')}), id {me.get('user_id')}")
        lim = ig(cfg, "GET", f"{cfg['ig_user_id']}/content_publishing_limit", {"fields": "quota_usage,config"})
        print(f"limite de publicação na Meta: {json.dumps(lim.get('data', lim), ensure_ascii=False)[:160]}"
              f" · teto da casa: {TETO_24H} por 24 h")
        print(f"token vale até: {cfg.get('expira', '?')[:10]}")
        if cfg.get("freio_ate") and dt.datetime.fromisoformat(cfg["freio_ate"]) > agora():
            print(f"parada até {cfg['freio_ate'][:16].replace('T', ' ')}: a Meta reclamou de limite")
    except SystemExit as e:
        ok = False; print(e)
    except Exception as e:  # noqa: BLE001
        ok = False; print(f"conta: erro ({e})")
    try:
        s = supa(ler_json(arq_conta(conta), {})); garantir_bucket(s); print(f"imagens: bucket {s['bucket']} ok em {s['url']}")
    except SystemExit as e:
        ok = False; print(e)
    except Exception as e:  # noqa: BLE001
        ok = False; print(f"imagens: erro ({e})")
    fila = ler_fila(conta)
    estados = {}
    for i in fila:
        estados[i["estado"]] = estados.get(i["estado"], 0) + 1
    resumo = ", ".join(f"{n} {e}" for e, n in sorted(estados.items())) or "vazia"
    print(f"fila: {resumo} · agendamento no Mac: {agendamento()}")
    print("tudo pronto" if ok else "falta configurar o que está acima")


def agendamento() -> str:
    if not PLIST.exists():
        return "desligado (--instalar)"
    r = subprocess.run(["launchctl", "list", ROTULO], capture_output=True)
    if r.returncode == 0:
        return "ligado"
    return ("instalado, mas o macOS não deixa rodar: Ajustes do Sistema > Geral > Itens de Início e Extensões > "
            "Permitir em segundo plano, ligar o do uv")


def instalar() -> None:
    # pelo uv, como a esteira e o radar: o python3 do sistema rodando pelo launchd não tem permissão no
    # Desktop ("Operation not permitted") e a leva não sai
    uv = shutil.which("uv") or str(Path.home() / ".local/bin/uv")
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    PLIST.write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>{ROTULO}</string>
  <key>ProgramArguments</key><array><string>{uv}</string><string>run</string><string>--quiet</string>
    <string>--script</string><string>{Path(__file__).resolve()}</string><string>--rodar</string></array>
  <key>WorkingDirectory</key><string>{RAIZ}</string>
  <key>StartInterval</key><integer>600</integer>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>{CASA / 'launchd.log'}</string>
  <key>StandardErrorPath</key><string>{CASA / 'launchd.log'}</string>
</dict></plist>
""")
    subprocess.run(["launchctl", "unload", str(PLIST)], capture_output=True)
    subprocess.run(["launchctl", "load", str(PLIST)], check=True)
    print(f"agendamento ligado: a cada 10 min o Mac confere a fila de {', '.join(contas())}")


def desinstalar() -> None:
    if PLIST.exists():
        subprocess.run(["launchctl", "unload", str(PLIST)], capture_output=True)
        PLIST.unlink()
    print("agendamento desligado")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--conta", help="o @ da conta, sem o @ (com uma conta ligada só, não precisa)")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--ligar", metavar="CONTA")
    g.add_argument("--colar-token", metavar="CONTA")
    g.add_argument("--checar", action="store_true")
    g.add_argument("--programar", type=Path)
    g.add_argument("--fila", action="store_true")
    g.add_argument("--rodar", action="store_true")
    g.add_argument("--agora")
    g.add_argument("--pausar")
    g.add_argument("--retomar")
    g.add_argument("--renovar", action="store_true")
    g.add_argument("--instalar", action="store_true")
    g.add_argument("--desinstalar", action="store_true")
    ap.add_argument("--pasta", help="com --ligar: a pasta do Instagram da conta, a partir da raiz do workspace")
    ap.add_argument("--quando", help="com --retomar: a nova hora, ex.: 2026-10-21T19:00:00-03:00")
    ap.add_argument("--seco", action="store_true", help="faz tudo menos falar com o Instagram e o Supabase")
    a = ap.parse_args()
    if a.ligar:
        if not a.pasta:
            raise SystemExit("--ligar precisa da --pasta do Instagram da conta")
        ligar(a.ligar, a.pasta)
    elif a.colar_token: colar_token(a.colar_token)
    elif a.checar:
        if not contas():
            print("nenhuma conta ligada ainda: --ligar <conta> --pasta <pasta>")
        for c in ([escolher(a.conta)] if a.conta else contas()):
            print(f"· {c}"); checar(c)
    elif a.programar:
        leva = a.programar.resolve()
        programar(escolher(a.conta or conta_da_pasta(leva)), leva)
    elif a.fila: mostrar_fila(escolher(a.conta))
    elif a.rodar: rodar([escolher(a.conta)] if a.conta else contas(), a.seco)
    elif a.agora: rodar([escolher(a.conta)], a.seco, so_id=a.agora)
    elif a.pausar or a.retomar:
        conta = escolher(a.conta)
        fila = ler_fila(conta)
        for i in fila:
            if i["id"] == (a.pausar or a.retomar):
                i["estado"] = "pausado" if a.pausar else "agendado"
                if a.retomar:
                    i["tentativas"] = 0
                    if a.quando:
                        dt.datetime.fromisoformat(a.quando)  # confere o formato
                        i["quando"] = a.quando
                    elif agora() - dt.datetime.fromisoformat(i["quando"]) > dt.timedelta(hours=ATRASO_MAX_H):
                        print(f"{i['id']}: a hora dele já passou; sem --quando, volta a ficar atrasado na próxima rodada")
        fila.sort(key=lambda i: i["quando"])
        gravar_json(caminho_fila(conta), fila); mostrar_fila(conta)
    elif a.renovar: c = escolher(a.conta); renovar_se_preciso(c, conta_cfg(c), forcar=True)
    elif a.instalar: instalar()
    elif a.desinstalar: desinstalar()


if __name__ == "__main__":
    main()
