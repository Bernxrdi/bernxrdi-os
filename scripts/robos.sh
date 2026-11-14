#!/bin/bash
# Os robôs deste Mac (os do _memoria/automacoes.md) como LaunchAgents do macOS: lista, liga e desliga.
# Um por vez, e só com o sim dele: este script nunca liga nada sozinho. Ligou ou desligou: o /atualizar
# registra no _memoria/automacoes.md (o script não escreve na memória).
#
# Uso:  scripts/robos.sh lista
#       scripts/robos.sh ligar <robo>
#       scripts/robos.sh desligar <robo>
# Robôs: radar · esteira-sexta · esteira-domingo · instagram-publicador
#
# Cada robô vira o LaunchAgent com.sistema.<robo>, roda pelo uv e guarda o log em ~/.local/share/<robo>/.
# Robô não usa IA: só roda script, e escreve só no próprio diário, em recados e na área dele.

set -u

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENTES="$HOME/Library/LaunchAgents"
DOMINIO="gui/$(id -u)"
UV="$(command -v uv 2>/dev/null || true)"
[ -n "$UV" ] || UV="$HOME/.local/bin/uv"
ROBOS="radar esteira-sexta esteira-domingo instagram-publicador"

rotulo() { echo "com.sistema.$1"; }
plist() { echo "$AGENTES/$(rotulo "$1").plist"; }

# o que cada robô roda, quando e o que precisa (bash 3 do macOS: sem dicionário, um case por campo)
script() {
  case $1 in
    radar) echo "marketing/youtube/scripts/radar.py" ;;
    esteira-sexta | esteira-domingo) echo "scripts/esteira.py" ;;
    instagram-publicador) echo "scripts/instagram-publicador.py" ;;
  esac
}
argumento() {
  case $1 in
    radar) echo "rodar" ;;
    esteira-sexta) echo "sexta" ;;
    esteira-domingo) echo "domingo" ;;
    instagram-publicador) echo "--rodar" ;;
  esac
}
quando() {
  case $1 in
    radar) echo "sexta, 22h" ;;
    esteira-sexta) echo "sexta, 19h" ;;
    esteira-domingo) echo "domingo, 6h" ;;
    instagram-publicador) echo "a cada 10 min" ;;
  esac
}
o_que_faz() {
  case $1 in
    radar) echo "lê o grupo do WhatsApp (só leitura) e separa nas pilhas" ;;
    esteira-sexta) echo "coleta os anúncios dos concorrentes de cada produto" ;;
    esteira-domingo) echo "deixa o /abrir pronto quando o lote de criativos está devido" ;;
    instagram-publicador) echo "publica a fila de cada conta na hora marcada" ;;
  esac
}
arquivo_de_log() {
  case $1 in
    radar) echo "$HOME/.local/share/radar/radar.log" ;;  # o mesmo do radar.py instalar
    *) echo "$HOME/.local/share/$1/launchd.log" ;;
  esac
}
agenda() {  # o pedaço do plist que diz quando roda (Weekday: 5 é sexta, 7 é domingo)
  case $1 in
    radar) echo "<key>StartCalendarInterval</key><dict><key>Weekday</key><integer>5</integer><key>Hour</key><integer>22</integer><key>Minute</key><integer>0</integer></dict>
  <key>RunAtLoad</key><false/>" ;;
    esteira-sexta) echo "<key>StartCalendarInterval</key><dict><key>Weekday</key><integer>5</integer><key>Hour</key><integer>19</integer><key>Minute</key><integer>0</integer></dict>" ;;
    esteira-domingo) echo "<key>StartCalendarInterval</key><dict><key>Weekday</key><integer>7</integer><key>Hour</key><integer>6</integer><key>Minute</key><integer>0</integer></dict>" ;;
    instagram-publicador) echo "<key>StartInterval</key><integer>600</integer>
  <key>RunAtLoad</key><true/>" ;;
  esac
}

# o que falta pro robô ter o que fazer (vazio = nada falta); "trava" = não liga sem isso
falta() {
  case $1 in
    radar)
      if ! grep -Eq '^[[:space:]]*grupo_whatsapp[[:space:]]*=[[:space:]]*"[^"]+"' "$RAIZ/marketing/youtube/radar.toml" 2>/dev/null; then
        echo "trava: falta o nome do grupo em marketing/youtube/radar.toml (grupo_whatsapp)"
      fi ;;
    esteira-sexta)
      ls "$RAIZ"/projetos/infoprodutos/*/marketing/concorrentes.md >/dev/null 2>&1 \
        || echo "aviso: nenhum produto com marketing/concorrentes.md ainda (roda e não faz nada)" ;;
    esteira-domingo)
      ls "$RAIZ"/projetos/infoprodutos/*/marketing/criativos-ativos.md >/dev/null 2>&1 \
        || echo "aviso: nenhum produto com marketing/criativos-ativos.md ainda (roda e não faz nada)" ;;
    instagram-publicador)
      ls "$HOME"/.local/share/instagram-publicador/contas/*.json >/dev/null 2>&1 \
        || echo "trava: nenhuma conta do Instagram ligada ainda (/publicar-instagram, modo LIGAR)" ;;
  esac
}

estado() {
  if launchctl print "$DOMINIO/$(rotulo "$1")" >/dev/null 2>&1; then
    echo "ligado"
  elif [ -f "$(plist "$1")" ]; then
    echo "instalado, mas o macOS não deixa rodar (Ajustes do Sistema > Geral > Itens de Início e Extensões > Permitir em segundo plano, ligar o do uv)"
  else
    echo "desligado"
  fi
}

conhecido() {
  for r in $ROBOS; do [ "$r" = "${1:-}" ] && return 0; done
  echo "robô desconhecido: ${1:-(nenhum)}. Os robôs: $ROBOS" >&2
  exit 1
}

lista() {
  printf '%s %-15s %s\n' "robô                  " "quando" "estado"  # "robô" tem acento: o printf conta byte
  for r in $ROBOS; do
    linha="$(estado "$r")"
    f="$(falta "$r")"
    [ -n "$f" ] && [ "$linha" != "ligado" ] && linha="$linha · ${f#*: }"
    printf '%-22s %-15s %s\n' "$r" "$(quando "$r")" "$linha"
    printf '%-22s %s\n' "" "$(o_que_faz "$r")"
  done
}

ligar() {
  r=$1
  if [ ! -x "$UV" ]; then
    echo "falta o uv (os robôs rodam por ele): scripts/conferir-mac.sh diz como instalar" >&2
    exit 1
  fi
  if [ ! -f "$RAIZ/$(script "$r")" ]; then
    echo "não achei $(script "$r") neste workspace: nada foi ligado" >&2
    exit 1
  fi
  f="$(falta "$r")"
  case $f in
    trava:*) echo "${f#trava: }: nada foi ligado" >&2; exit 1 ;;
    aviso:*) echo "${f#aviso: }" ;;
  esac
  log="$(arquivo_de_log "$r")"
  mkdir -p "$(dirname "$log")" "$AGENTES"
  cat > "$(plist "$r")" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$(rotulo "$r")</string>
  <key>ProgramArguments</key>
  <array>
    <string>$UV</string><string>run</string><string>--quiet</string><string>--script</string>
    <string>$RAIZ/$(script "$r")</string><string>$(argumento "$r")</string>
  </array>
  <key>WorkingDirectory</key><string>$RAIZ</string>
  <key>EnvironmentVariables</key>
  <dict>
    <key>HOME</key><string>$HOME</string>
    <key>PATH</key><string>$HOME/.local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
  </dict>
  $(agenda "$r")
  <key>StandardOutPath</key><string>$log</string>
  <key>StandardErrorPath</key><string>$log</string>
</dict>
</plist>
EOF
  if ! plutil -lint -s "$(plist "$r")"; then
    rm -f "$(plist "$r")"
    echo "o agendamento saiu com defeito e foi apagado: nada foi ligado" >&2
    exit 1
  fi
  launchctl bootout "$DOMINIO/$(rotulo "$r")" >/dev/null 2>&1
  if ! launchctl bootstrap "$DOMINIO" "$(plist "$r")" 2>/dev/null; then
    echo "o agendamento ficou instalado, mas o macOS não deixou rodar: Ajustes do Sistema > Geral >"
    echo "Itens de Início e Extensões > Permitir em segundo plano, ligar o do uv. Depois: scripts/robos.sh lista"
    exit 1
  fi
  echo "ligado: $r · $(quando "$r") · log em $log"
  echo "entra no _memoria/automacoes.md pelo /atualizar (estado ligado, desde hoje)"
}

desligar() {
  r=$1
  launchctl bootout "$DOMINIO/$(rotulo "$r")" >/dev/null 2>&1
  rm -f "$(plist "$r")"
  echo "desligado: $r (o script, a fila e os dados ficam onde estão)"
  echo "entra no _memoria/automacoes.md pelo /atualizar (estado desligado)"
}

case ${1:-} in
  lista) lista ;;
  ligar) conhecido "${2:-}"; ligar "$2" ;;
  desligar) conhecido "${2:-}"; desligar "$2" ;;
  *) sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
