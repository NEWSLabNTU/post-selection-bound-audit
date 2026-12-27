set -u
# CL1017-17 read-only survey on 133: tmux present, own tmux sessions, NAS seed folders 20261007 and 20261008 of this line
# (names, sizes, times; no content), seed-06 process ids. No writes.
date -Iseconds
command -v tmux && tmux -V; tmux ls 2>&1 | head -5
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
for s in 20261007 20261008; do echo "== $N/$s"; ls -la --time-style=+%m-%d_%H:%M "$N/$s" 2>&1 | cut -c1-200 | head -40; done
echo "== 20261007 depth2"; find "$N/20261007" -maxdepth 2 -newer "$N/20261007" 2>/dev/null | head -5; find "$N/20261007" -maxdepth 3 | sed "s#$N/##" | head -60
echo "SEED06_PROCS $(pgrep -u thsxw -f 'certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py' | tr '\n' ' ')"
echo CL1017_17_SURVEY133_END
