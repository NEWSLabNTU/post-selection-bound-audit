# usage: bash watch_after08.sh LOOKS     one read-only look at 118 every 20 minutes; ends when the follow-up of 08 has ended, or its two processes are gone without an end line
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec
for i in $(seq 1 "$1"); do
  s="after08_w$(date +%d%H%M%S)"
  t=$("/c/Program Files/Git/bin/bash.exe" score_gates/look.sh "$s" look_after08.sh 2>&1)
  if ! grep -q AFTER08_END <<<"$t"; then echo "$(date '+%F %T') no answer from 118"; sleep 600; continue; fi
  echo "$(date '+%F %T') $(grep -E 'READBACK_EXIT|NOT_READ_BACK|full start|FULL_EXIT|listed above|AFTER_END|plan exit|try [0-9]|exit [0-9]+ waits|waits for host|CAUSE_END' <<<"$t" | tail -1 | cut -c1-200)"
  if grep -q "AFTER_END" <<<"$t"; then grep "AFTER_END\|CAUSE_END\|listed above" <<<"$t"; echo FOLLOW_UP_ENDED "$s"; exit 0; fi
  if grep -qE "prod_certificate_s08 (NOT_READ_BACK|READBACK_EXIT [1-9])" <<<"$t"; then echo "READBACK NOT CLEAN $s"; exit 0; fi
  if ! grep -q "bash tools/after_prod_s08.sh" <<<"$t"; then echo "FOLLOW-UP PROCESS GONE WITHOUT AN END LINE $s"; exit 0; fi
  sleep 1200
done
echo GAVE_UP
