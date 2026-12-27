"""On the PC: one script that runs several released step scripts one after the other over one connection.  Nothing is sent here.
make_send.py OUT_FILE SCRIPT SHA256 [SCRIPT SHA256 ...]
Each script is carried as it is (base64), its digest is checked on the server before the FIRST one runs, and it is run by bash from a pipe of its own, with an empty standard input, so a program in it cannot read what follows.
If one ends with another code than 0 the rest is not run.  At the end the tmux sessions of the line are listed."""
import base64
import hashlib
import sys
from pathlib import Path

out, pairs = Path(sys.argv[1]), list(zip(sys.argv[2::2], sys.argv[3::2]))
assert pairs and len(sys.argv) % 2 == 0
parts = ["# released step scripts, sent together; each is checked by its digest before the first one runs", 'set -u', 'nvidia-smi', "date '+SEND %F %T %z'"]
for i, (f, want) in enumerate(pairs, 1):
    b = Path(f).read_bytes()
    assert hashlib.sha256(b).hexdigest() == want, f
    parts += ["B%d='%s'" % (i, base64.b64encode(b).decode()), 'S=$(echo "$B%d" | base64 -d | sha256sum | cut -c1-64); echo "%s $S"; [ "$S" = %s ] || { echo "STOP digest differs; nothing was run"; exit 2; }' % (i, Path(f).name, want)]
for i, (f, _) in enumerate(pairs, 1):
    parts += ['echo "== %s"; bash <(echo "$B%d" | base64 -d) < /dev/null; r=$?; echo "RC_%d $r"; [ $r -eq 0 ] || { echo "STOP %s ended with $r; the rest is not run"; exit 3; }' % (Path(f).name, i, i, Path(f).name)]
parts += ['echo "== sessions"', "tmux ls -F '#{session_name} created #{t:session_created}' | grep '^wfp7_'", "date '+END %F %T %z'", '']
with out.open('xb') as h:
    h.write('\n'.join(parts).encode())
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.stat().st_size, out.name)
