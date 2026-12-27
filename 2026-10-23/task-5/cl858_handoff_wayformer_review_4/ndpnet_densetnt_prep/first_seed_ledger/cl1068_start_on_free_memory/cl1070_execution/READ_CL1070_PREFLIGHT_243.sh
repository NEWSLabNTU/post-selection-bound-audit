nvidia-smi -i 0 --query-gpu=index,uuid,memory.free,memory.used,memory.total --format=csv,noheader,nounits
set -eu
echo "SERVER_TIME $(date -Is)"
N=/home/thsxw/ndpnet_noise_CL1017_33_a01
S07=/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
S08=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
R07=$S07/runtime_s07_formal_20261210
G=GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb
echo "GPU_PROCESS_TABLE"
nvidia-smi -i "$G" --query-compute-apps=pid,used_memory --format=csv,noheader,nounits | while IFS=, read -r raw mem; do
 p=$(printf '%s' "$raw" | tr -d ' ')
 case "$p" in ''|*[!0-9]*) continue;; esac
 info=$(ps -p "$p" -o user=,lstart=,comm= 2>/dev/null || :)
 echo "PID=$p MIB=$mem $info"
 if test "$(ps -p "$p" -o user= | tr -d ' ')" = thsxw; then
   if tr '\000' '\n' < "/proc/$p/cmdline" | grep -Fxq "$S08/ledger_ndpnet_20261008"; then
     printf 'MATCH08_CANDIDATE %s ' "$p"; tr '\000' ' ' < "/proc/$p/cmdline"; echo
   fi
 fi
done
echo "WAITER_SESSIONS"
tmux list-panes -a -F '#{session_name} #{pane_pid} #{pane_dead} #{pane_current_command}' 2>/dev/null | grep -E '^ndp_noise_cl(1017_36|1031_172800) ' || :
ps -u thsxw -o pid=,lstart=,args= | grep '[p]ython.*WAIT_NDP_NOISE_CL1017_36_CANDIDATE.py' || :
for f in "$N/wait_cl1017_36.log" "$N/wait_cl1031_172800.log"; do
 if test -f "$f"; then echo "WAITER_LOG $(stat -c '%n bytes=%s modified=%y' "$f")"; tail -n 12 "$f"; fi
done
if test -f "$N/runtime/STARTED"; then echo STARTED_PRESENT; cat "$N/runtime/STARTED"; else echo STARTED_ABSENT; fi
echo "LEDGER07"
if test -f "$R07/exit.txt"; then printf 'EXIT07 '; cat "$R07/exit.txt"; stat -c 'EXIT07_MTIME %y' "$R07/exit.txt"; fi
grep -E '^NDP_LEDGER_PROGRESS |NDP07_FORMAL_READBACK_COMPLETE' "$R07/run.log" | tail -3 || :
P07="$S07/ledger_ndpnet_20261007/receipt.json"
if test -f "$P07"; then
 sha256sum "$P07"
 python3 -B - "$P07" <<'PY'
import sys,json
with open(sys.argv[1]) as f:j=json.load(f)
print("RECEIPT07",json.dumps({k:j.get(k) for k in ("model","seed","predictions","checkpoint_sha256","action_table_sha256")},sort_keys=True))
PY
fi
echo "LEDGER08"
if test -f "$S08/exit.txt"; then printf 'EXIT08 '; cat "$S08/exit.txt"; else echo EXIT08_ABSENT; fi
grep -E '^NDP_LEDGER_PROGRESS |NDP08_FORMAL_READBACK_COMPLETE' "$S08/production.log" | tail -6 || :
stat -c 'LOG08_MTIME %y' "$S08/production.log"
echo "SERVER_END $(date -Is)"
cd /home/thsxw/ndpnet_noise_CL1017_33_a01
test ! -e runtime/STARTED || { echo "STARTED_EXISTS"; cat runtime/STARTED; exit 28; }
printf '%s  %s\n' 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242 CONFIG_NDP_NOISE_CL1031_WAIT172800.json | sha256sum -c -
python3 -B - <<'PY'
import json,os,subprocess
from pathlib import Path
cfg=json.loads(Path('CONFIG_NDP_NOISE_CL1031_WAIT172800.json').read_text())
def verify(spec):
    p=Path(spec['exit'])
    if not p.is_file(): return False
    assert p.read_text().strip()==spec['exit_ok'],str(p)
    with Path(spec['log']).open('rb') as f:
        f.seek(max(0,f.seek(0,2)-256*1024))
        assert spec['marker'].encode() in f.read(),spec['marker']
    receipt=json.loads(Path(spec['receipt']).read_bytes())
    assert all(receipt.get(k)==v for k,v in spec['receipt_fields'].items()),str(spec['receipt'])
    return True
assert verify(cfg['main07']),'07 terminal receipt absent'
out=subprocess.check_output(['nvidia-smi','-i',cfg['gpu_uuid'],'--query-compute-apps=pid,used_memory','--format=csv,noheader,nounits'],text=True)
own=[]
for line in out.splitlines():
    pid,mib=map(int,line.split(','))
    p=Path('/proc')/str(pid)
    try:
        if p.stat().st_uid==os.getuid() and all(x.encode() in (p/'cmdline').read_bytes().split(b'\0') for x in cfg['worker08_exact_argv_tokens']):
            own.append(pid)
    except FileNotFoundError: pass
done=verify(cfg['main08'])
assert len(own)==1 or (not own and done),(own,done)
print("CL1070_PRECONDITIONS_PASS own08=%s terminal08=%s"%(own,done),flush=True)
PY
