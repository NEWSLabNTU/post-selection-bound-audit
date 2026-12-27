# usage: bash watch_cert08.sh LOOKS     one read-only look at 118 every 30 minutes; ends when the certificate of 08 has ended, or an error file is not empty
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec
for i in $(seq 1 "$1"); do
  s="cert08_w$(date +%d%H%M%S)"
  t=$("/c/Program Files/Git/bin/bash.exe" score_gates/look.sh "$s" prod08_formal_end.sh 2>&1)
  if ! grep -q FORMAL_END_READ <<<"$t"; then echo "$(date '+%F %T') no answer from 118"; sleep 900; continue; fi
  echo "$(date '+%F %T') $(grep '"progress"' <<<"$t" | tail -1 | grep -o '"actions": [0-9]*') errors $(grep ' total' <<<"$t" | awk '{print $1}')"
  if grep -q "end prod_certificate_s08" <<<"$t"; then grep "prod_certificate_s08" <<<"$t" | head -4; echo CERT_ENDED "$s"; exit 0; fi
  if ! grep -q "^0 total" <<<"$t"; then echo "ERROR FILE NOT EMPTY $s"; exit 0; fi
  sleep 1800
done
echo GAVE_UP
