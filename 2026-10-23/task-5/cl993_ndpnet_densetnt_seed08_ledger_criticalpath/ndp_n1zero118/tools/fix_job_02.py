"""ndp_job.sh: PROCS may hold one number for both cards or two numbers, card 0 then card 1. The shards of the two cards then measure one against two processes on 118 itself. Nothing else changes. The version before stays as outputs/ndp_job_01.sh."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'code/ndp_job.sh'; b = p.read_bytes(); assert hashlib.sha256(b).hexdigest().startswith('269cf4d1'); (H / 'outputs/ndp_job_01.sh').open('xb').write(b); a = b.decode()
for x, y, n in (
    ('# PROCS holds the number of processes per card. ', '# PROCS holds the number of processes per card: one number for both, or two numbers, card 0 and card 1. ', 1),
    ('procs() { case "$(cat "$J/PROCS" 2>/dev/null)" in 1|2|3) cat "$J/PROCS" ;; *) return 1 ;; esac; }', 'procs() {  # card 0 or 1\n  local a="" b="" r=""; [ -e "$J/PROCS" ] || return 1; read -r a b r < "$J/PROCS"; b=${b:-$a}; case "$a/$b/$r" in [123]/[123]/) if [ "${1:-0}" = 1 ]; then echo "$b"; else echo "$a"; fi ;; *) return 1 ;; esac\n}', 1),
    ('for i in $(seq "$(procs)"); do worker', 'for i in $(seq "$(procs "${1#gpu}")"); do worker', 1),
    ('log "JOB_START session $SID pid $$ processes per card $(procs)"', 'log "JOB_START session $SID pid $$ processes on card 0 $(procs 0) on card 1 $(procs 1)"', 1),
    ('or PROCS is not 1, 2 or 3"', 'or PROCS does not hold 1, 2 or 3 for each card"', 1),
): assert a.count(x) == n, x; a = a.replace(x, y)
p.write_bytes(a.encode()); print(hashlib.sha256(a.encode()).hexdigest())
