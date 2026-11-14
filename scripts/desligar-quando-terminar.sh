#!/bin/zsh
# Desliga o Mac quando a sessão de edição de vídeo terminar e deixa o vídeo final
# pra abrir sozinho no QuickTime no próximo login.
#
# Uso:   nohup caffeinate -i zsh scripts/desligar-quando-terminar.sh <pasta-do-episodio> <sessao.jsonl> &!
#        zsh scripts/desligar-quando-terminar.sh <pasta-do-episodio> <sessao.jsonl> --teste   (só mostra)
#
# Terminou quando: a sessão escreve o caminho do vídeo final em ~/.local/share/desligar/pronto,
# ou a sessão fica 20 min parada sem nenhum render rodando.
# Até 05:15 sem terminar: não desliga, abre o vídeo mais novo e deixa recado.
# Sem IA, sem sudo. O caffeinate segura o Mac acordado enquanto espera.

EP=${1:?pasta do episódio}
SESSAO=${2:?transcrição da sessão (.jsonl)}
DIR=~/.local/share/desligar
SINAL=$DIR/pronto
LOG=$DIR/log.txt
PLIST=~/Library/LaunchAgents/com.sistema.abrir-video.plist
RECADOS=${0:A:h:h}/_memoria/recados   # a raiz do workspace é a pasta acima de scripts/
PARADO=1200
mkdir -p $DIR

log() { print -r -- "$(date '+%d/%m %H:%M:%S') $*" >> $LOG }
render_rodando() { pgrep -qf 'ffmpeg|hyperframes.*render|chrome-headless|mflux|whisper' }

video_final() {
  local v
  [[ -s $SINAL ]] && v=$(head -1 $SINAL)
  if [[ ! -f $v ]]; then
    local lista=( $EP/(editado|pra-subir)/*.mp4(N.om) )
    v=${lista[1]}
  fi
  print -r -- $v
}

recado() {
  mkdir -p $RECADOS
  print -r -- "# Desligar quando terminar · $(date '+%d/%m/%Y %H:%M')

$*

Log: \`$LOG\`" > $RECADOS/$(date +%F)-desligar.md
}

abrir_no_login() {
  cat > $PLIST <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.sistema.abrir-video</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/sh</string>
    <string>-c</string>
    <string>rm -f "$PLIST"; sleep 25; /usr/bin/open -a "QuickTime Player" "\$0"</string>
    <string>$1</string>
  </array>
  <key>RunAtLoad</key><true/>
</dict>
</plist>
EOF
}

prazo=$(date -j -f '%Y-%m-%d %H:%M' "$(date +%F) 05:15" +%s)
(( prazo <= $(date +%s) )) && (( prazo += 86400 ))

if [[ $3 == --teste ]]; then
  print "vídeo: $(video_final)"
  print "sessão parada há $(( ($(date +%s) - $(stat -f %m $SESSAO)) / 60 )) min"
  render_rodando && print "render rodando" || print "nenhum render"
  print "prazo: $(date -r $prazo '+%d/%m %H:%M')"
  exit 0
fi

rm -f $SINAL
log "vigiando ${EP:t} (sessão ${SESSAO:t:r}), prazo $(date -r $prazo '+%d/%m %H:%M')"
ultimo_render=$(date +%s)
while true; do
  agora=$(date +%s)
  render_rodando && ultimo_render=$agora
  if [[ -s $SINAL ]] && (( agora - ultimo_render >= 120 )); then
    log "sinal da sessão: $(head -1 $SINAL)"; break
  fi
  mod=$(stat -f %m $SESSAO 2>/dev/null || print $agora)
  if (( agora - mod >= PARADO && agora - ultimo_render >= PARADO )); then
    log "sessão parada há $(( (agora - mod) / 60 )) min, sem render"; break
  fi
  if (( agora >= prazo )); then
    v=$(video_final)
    log "prazo estourou com a sessão trabalhando; abrindo $v sem desligar"
    [[ -f $v ]] && /usr/bin/open -a "QuickTime Player" $v
    recado "A edição não terminou até 05:15, então o Mac ficou ligado. Abri o vídeo mais novo no QuickTime: \`$v\`. A sessão \"Editar vídeos\" continua de onde estava."
    exit 0
  fi
  sleep 60
done

v=$(video_final)
if [[ -f $v ]]; then
  abrir_no_login $v
  log "no próximo login abre $v"
else
  log "nenhum vídeo achado em $EP"
fi
recado "A edição terminou e o Mac desligou às $(date '+%H:%M'). Vídeo que abriu no login: \`$v\`."
log "desligando"
osascript -e 'tell application "System Events" to shut down' >> $LOG 2>&1
sleep 300
log "não desligou em 5 min, tentando pelo loginwindow"
osascript -e 'tell application "loginwindow" to «event aevtrsdn»' >> $LOG 2>&1
sleep 300
log "não desligou: algum app segurou"
rm -f $PLIST
[[ -f $v ]] && /usr/bin/open -a "QuickTime Player" $v
recado "A edição terminou, mas o Mac não desligou (algum app segurou o desligamento; o log diz qual tentativa falhou). Deixei o vídeo aberto no QuickTime: \`$v\`."
