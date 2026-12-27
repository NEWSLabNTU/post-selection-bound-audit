# Rehearsal stand-in for read08_root.sh (CL1017-16 section 4): reads no ledger.
# Usage: bash standin_read08.sh <state file>
# Each call adds one to the counter in <state file> and prints a JSON line shaped like read08_root.sh output, with the
# 20261008 boundary at now, rows = 1000 x counter, windows = counter.
python3 -B - "$@" <<'PY'
import datetime, json, sys
from pathlib import Path
s = Path(sys.argv[1])
n = int(s.read_text()) + 1 if s.exists() else 1
s.write_text(str(n))
t = datetime.datetime.now().astimezone().isoformat()
print(json.dumps(dict(script='standin_read08.sh', ledgers={'20261008': dict(boundary=dict(seen=t, rows=1000 * n, windows=n),
                                                                             writer_pid=None)})), flush=True)
PY
