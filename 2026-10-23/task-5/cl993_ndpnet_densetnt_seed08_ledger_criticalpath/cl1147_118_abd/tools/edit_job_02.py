"""Edit of my own draft job.sh after PC test abd_t2 (D lane failed): guard() counted in the global k, which item_d uses as the
number of processes. Every variable set inside a function is now local to it."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/job.sh'; s = p.read_bytes().decode()
for a, b in (('  k=0\n  while :; do\n', '  local k=0 f\n  while :; do\n'),
             ('item() { st=$2;', 'item() { local st=$2;'),
             ('  tag=$1 lim=$2; shift 2\n', '  local tag=$1 lim=$2; shift 2\n'),
             ('  wait "$2"; frc=$?\n', '  local frc; wait "$2"; frc=$?\n'),
             ('  guard "$1" || return $?\n  start "$@"; c=$CHILD;', '  local c; guard "$1" || return $?\n  start "$@"; c=$CHILD;'),
             ('item_a() {  # 0 all done; first non-zero code otherwise\n', 'item_a() {  # 0 all done; first non-zero code otherwise\n  local s p rc\n'),
             ('item_b() {\n', 'item_b() {\n  local b pairs\n'),
             ('item_d() {\n', 'item_d() {\n  local k i c rc sp bad pids\n')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('ok')
