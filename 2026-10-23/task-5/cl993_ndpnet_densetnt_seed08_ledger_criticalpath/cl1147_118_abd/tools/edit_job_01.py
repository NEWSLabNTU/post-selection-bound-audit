"""Edit of my own draft job.sh before its first run: a stop at a YIELD file is written as YIELDED, not FAILED."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/job.sh'; s = p.read_bytes().decode()
for a, b in (('item() { log "ITEM $1 $2 rc=$3 ${4:-}"; echo "ITEM $1 $2 rc=$3 ${4:-}" > "$J/results/$1.txt"; }',
              'item() { st=$2; [ "$3" = 91 ] && [ "$st" = FAILED ] && st=YIELDED; log "ITEM $1 $st rc=$3 ${4:-}"; echo "ITEM $1 $st rc=$3 ${4:-}" > "$J/results/$1.txt"; }'),
             ('"ITEM <name> <DONE|FAILED|NOT_RUN> rc=<n>"', '"ITEM <name> <DONE|FAILED|YIELDED|NOT_RUN> rc=<n>"')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('ok')
