# On the PC; replaces gate_cl1037/watch_gate_r1.sh. The reading now happens on the servers (tmux window "obs", every 30 min); this only r3: fetch_obs_r2.sh.
# r4: fetches it on 12-13 at 17:45 and 20:30 and on 12-14 at 08:30 (CL1023 section 3, CL1037 report r2 section 8), up to 4 tries per host 4 min apart. A PC that is off or a
# connection that times out loses no reading. Ends at once when a queue reports a stop. Read-only.
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; k=0; stopped=0; nap() { read -t "$1" < <(sleep "$1") || true; }
for at in "2026-12-13 17:45:00" "2026-12-13 20:30:00" "2026-12-14 08:30:00"; do k=$((k+1)); t=$(date -d "$at" +%s)
  while [ "$(date +%s)" -lt "$t" ]; do nap 60; done; ok139=; ok133=
  for try in 1 2 3 4; do for h in 139 133; do v=ok$h; [ -n "${!v}" ] && continue; f=records/ssh${h}_83_fetch_${k}_$try.txt
      timeout 90 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.$h 'bash -s' < tmux_audit_20261213/fetch_obs_r2.sh > $f 2>&1; echo "SSH_RC $?" >> $f
      if grep -q '^FETCH_END' $f; then eval "$v=1"; echo "#### $h fetch $k try $try $(date -Iseconds)"; grep -E '^(OBS_|START_CODE)' $f; tac $f | sed '/^SNAPSHOT [0-9]/q' | tac | cut -c1-400; grep -qE 'EVENT .* SQ_(STOP|REPORT|GAVE_UP|NAS_SLOW)|SQ_SPACE_LOW' $f && stopped=1
      else echo "#### $h fetch $k try $try failed: $(tail -n 2 $f | tr '\n' ' ' | cut -c1-200)"; fi; nap 7; done
    [ -n "$ok139" ] && [ -n "$ok133" ] && break; [ $try -lt 4 ] && nap 240; done
  [ $stopped = 1 ] && break; done; echo "WATCH_END reads $k stopped $stopped $(date -Iseconds)"
