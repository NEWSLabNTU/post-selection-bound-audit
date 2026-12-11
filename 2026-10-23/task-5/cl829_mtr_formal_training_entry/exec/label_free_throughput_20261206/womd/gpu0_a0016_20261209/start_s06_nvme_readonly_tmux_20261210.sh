set -eu
r=/home/thsxw/mtr_formal_241/throughput06_20261206
p="$r/production_s06_gpu0_20261209"
test -f "$p/nvme_resume.log"
test ! -e "$p/nvme_watch_20261210.log"
cat > "$p/watch_nvme_readonly_20261210.py" <<'PY'
from datetime import datetime
from pathlib import Path
import json,time
r=Path('/home/thsxw/mtr_formal_241/throughput06_20261206')
p=r/'production_s06_gpu0_20261209'
root=r/'inputs_full_s06_20261209'
inp=json.loads((root/'INPUT.json').read_bytes())['windows']
chosen=json.loads((root/'SELECTION.json').read_bytes())['windows']
keys=[Path(w['file']).name for w in inp]
for i in range(13):
    names={f.name for f in (p/'certificate/w').glob('*.npz')}
    n=len(names)
    log=(p/'nvme_resume.log').read_text(errors='replace')
    marker=[s for s in log.splitlines() if s.startswith(('LEDGER_GPU_EXIT','LEDGER_VERIFY_EXIT','READBACK_PASS'))]
    prefix=names==set(keys[:n])
    print(datetime.now().astimezone().isoformat(), 'windows',n,'actions',sum(w['n_actions'] for w in chosen[:n]) if prefix else 'UNKNOWN','status',marker,flush=True)
    if any(s.startswith('LEDGER_VERIFY_EXIT') or (s.startswith('LEDGER_GPU_EXIT') and s.split()[2]!='0') for s in marker):
        break
    if i<12:time.sleep(600)
PY
tmux new-session -d -s mtr06_nvme_readonly "python3 -B '$p/watch_nvme_readonly_20261210.py' >> '$p/nvme_watch_20261210.log' 2>&1"
tmux list-panes -t mtr06_nvme_readonly -F '#{pane_pid} #{pane_dead}'
sleep 2
tail -4 "$p/nvme_watch_20261210.log"
