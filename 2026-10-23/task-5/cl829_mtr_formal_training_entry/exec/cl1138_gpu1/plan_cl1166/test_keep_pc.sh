# PC test of keep_share_133.sh with a stand-in queue that writes the lines of one round per start. usage: bash test_keep_pc.sh NEW_FOLDER
set -u; T=$(cygpath -u "$1"); mkdir "$T" || exit 3; K=$(cd "$(dirname "$0")" && pwd)/keep_share_133.sh; ok=0; all=0
mkdir "$T/bin"; printf '#!/usr/bin/bash\necho ${FAKE_RUNNING:-0}\n' > "$T/bin/pgrep"; chmod +x "$T/bin/pgrep"
S='2026-12-14T00:00:00+08:00 '
one() { # name, expected exit code, expected last word, rounds...
  local name=$1 rc=$2 word=$3 d="$T/$((all+1))" k=0 r got; shift 3; mkdir "$d"; echo "${S}SQ_START old" > "$d/queue.log"; echo "${S}SQ_NAS_SLOW x" >> "$d/queue.log"; echo "${S}SQ_DONE computed" >> "$d/queue.log"
  for r in "$@"; do k=$((k+1)); { echo "${S}SQ_START host 133"; for w in $r; do echo "${S}SQ_$w x"; done; } > "$d/round_$k"; done
  printf 'i=$(( $(cat i 2>/dev/null || echo 0) + 1 )); echo $i > i; cat round_$i\n' > "$d/share_queue_r1.sh"
  PATH="$T/bin:$PATH" KEEP_P="$d" KEEP_PAUSE=0 KEEP_SHA=${BAD_SHA:-$(sha256sum < "$d/share_queue_r1.sh" | cut -d' ' -f1)} /usr/bin/bash "$K" > "$d/out" 2>&1; got=$?
  all=$((all+1)); if [ $got = "$rc" ] && tail -n 1 "$d/out" | grep -q " $word " && [ "$(cat "$d/i" 2>/dev/null || echo 0)" = "${STARTS:-$#}" ]; then ok=$((ok+1)); echo "CASE PASS $name | $(tail -n 1 "$d/out" | cut -d' ' -f2-)"; else echo "CASE FAIL $name | rc $got starts $(cat "$d/i" 2>/dev/null) $(tail -n 1 "$d/out")"; fi; }
one "runs to the end in one round" 0 KEEP_DONE "COMPUTED COMPUTED NONE_LEFT DONE"
one "one stall after normal segments, then to the end" 0 KEEP_DONE "COMPUTED COMPUTED NAS_SLOW DONE" "COMPUTED NONE_LEFT DONE"
one "slow in the first segment after the start: ends, no third start" 4 KEEP_STOP "COMPUTED COMPUTED COMPUTED NAS_SLOW DONE" "COMPUTED NAS_SLOW DONE"
one "a stop of the queue is not started again" 4 KEEP_STOP "COMPUTED STOP"
one "slow, then a failed check at the end: not started again" 4 KEEP_STOP "COMPUTED COMPUTED NAS_SLOW STOP"
one "ended without any known line" 4 KEEP_STOP "COMPUTED"
BAD_SHA=0000 STARTS=0 one "other bytes of the queue: refused, nothing started" 3 KEEP_REFUSED "NONE_LEFT DONE"
export FAKE_RUNNING=1; STARTS=0 one "a queue is running: refused, nothing started" 3 KEEP_REFUSED "NONE_LEFT DONE"
echo "TEST_KEEP_PC $ok of $all $([ $ok = $all ] && echo ALL_PASS || echo FAIL)"
