set -u; umask 077
# On 133, in tmux: starts the installed share_queue_r1.sh (same bytes, same state and claims: finished rows are skipped) again after its slow-NAS stop, so that the card does not stay
# empty until somebody reads the log. One pause of PAUSE s after such a stop. Two such stops without a normal segment between them: the NAS is slow for good, KEEP_STOP, report.
# Any other end than SQ_NONE_LEFT or SQ_NAS_SLOW: KEEP_STOP, nothing is started again. Sends no signal, deletes nothing, no labels. usage: bash keep_share_133.sh
P=${KEEP_P:-/var/tmp/thsxw_mtr_womd_share_pkg_20261212}; PAUSE=${KEEP_PAUSE:-600}; WANT=${KEEP_SHA:-193c739de0a014ab27e214e2779298684166a2fcdc2a5aa52aca24d6cac79903}
log() { echo "$(date -Iseconds) $*"; }
cd "$P" || exit 3
[ "$(sha256sum < share_queue_r1.sh | cut -d' ' -f1)" = "$WANT" ] || { log "KEEP_REFUSED another share_queue_r1.sh"; exit 3; }
tail -n 1 queue.log | grep -q ' SQ_DONE ' || { log "KEEP_REFUSED the queue has not ended with SQ_DONE"; exit 3; }
[ "$(pgrep -u "$(id -un)" -fc '[s]hare_queue_r1.sh 133')" = 0 ] || { log "KEEP_REFUSED a queue is running"; exit 3; }
n=0
while :; do
  n=$((n+1)); log "KEEP_START round $n"; bash share_queue_r1.sh 133 >> queue.log 2>&1
  m=$(awk '/ SQ_START /{b=""} {b=b $0 "\n"} END{printf "%s", b}' queue.log); c=$(printf '%s\n' "$m" | grep -c ' SQ_COMPUTED ')
  if printf '%s\n' "$m" | grep -q ' SQ_NONE_LEFT'; then log "KEEP_DONE all rows are given out, computed in this round $c"; exit 0; fi
  if ! printf '%s\n' "$m" | grep -q ' SQ_NAS_SLOW ' || ! printf '%s\n' "$m" | tail -n 1 | grep -q ' SQ_DONE '; then log "KEEP_STOP the queue ended otherwise: $(printf '%s\n' "$m" | tail -n 1 | cut -c1-300): report"; exit 4; fi
  [ "$c" -le 1 ] && { log "KEEP_STOP writing to the NAS was slow in the first segment after a start again: report"; exit 4; }
  log "KEEP_PAUSE $PAUSE s after a slow-NAS stop, computed in this round $c"; sleep "$PAUSE"
done
