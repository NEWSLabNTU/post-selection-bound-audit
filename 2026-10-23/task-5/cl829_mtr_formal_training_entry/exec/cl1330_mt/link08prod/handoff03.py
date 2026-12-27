from contact08 import w,deliver,check
disk=(w.parent/'link08r2/wd139.cmd').read_text()
assert 'nvidia' not in disk and 'Q_GETQUOTA' in disk
deliver('rights03',check+"""date -Is
tmux list-panes -t 'MT_CL1330_08_parent' -F 'parent #{pane_pid} dead #{pane_dead}'
stat -c '%n %a %u %s' . reserved journal parent.errors parent.receipt
for n in parent.exit HOLD COMMON_STOP journal/HOLD journal/COMMON_STOP reserved/HOLD reserved/COMMON_STOP reserved/issue08.once reserved/approval.pins reserved/approved.pending clearance.json journal/DEFERRED journal/release08.json source/release08.json; do
 if test -e "$n" || test -L "$n"; then echo "CONFLICT $n";exit 45;fi
done
test ! -s parent.errors
sha256sum reserved/challenge journal/event journal/review07.json reserved/transfer auto139/DELTA.tsv overlay/PACKAGE.sha256
/usr/bin/python3 -IBS - <<'GUARD'
import os
from pathlib import Path
base=Path('/home/thsxw/MT139-CL1311-07-a01')
for p in [base,Path(str(base)+'.CL1324'),Path(str(base)+'.CL1324/reserved'),Path(str(base)+'.CL1330'),Path(str(base)+'.CL1330_07B'),Path('/home/thsxw/MT_CL1330_07B')]:
 assert p.resolve(strict=True)==p and not os.path.lexists(p/'COMMON_STOP')
for p in [Path(str(base)+'.CL1330_07B'),Path('/home/thsxw/MT_CL1330_07B')]:
 assert not os.path.lexists(p/'HOLD')
print('no new stop or competing 08 receipt')
GUARD
ulimit -n
"""+disk)
