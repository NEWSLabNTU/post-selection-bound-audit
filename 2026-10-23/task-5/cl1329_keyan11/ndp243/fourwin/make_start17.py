"""PC only. Writes start17_01.sh from a saved ruling of the owner about the folder of the 06 weight. usage: python -I -B make_start17.py <T5> <ruling file on the PC>
The ruling file must name the folder; without it nothing is written."""
import base64, hashlib, sys
from pathlib import Path
D, T, R = Path(__file__).resolve().parent, Path(sys.argv[1]), Path(sys.argv[2]); b = R.read_bytes(); folder = '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243/weights/20261006'
assert folder in b.decode('utf-8'), 'the ruling does not name the folder'
b32 = base64.b32encode(b).decode(); put = '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120))
text = r'''nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# 243, research 11: the four passes of shard 17 (aab9520c), after the owner allowed the read of the 06 weight folder. Own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
date -Is
cd "$D"
sha256sum -c SUMS
test ! -e ALLOW_17.txt; test ! -e s17; test ! -e chain17.sh
grep -q 'S18 rc=0' chain.log || { echo "REFUSED: shard 18 has not ended well"; exit 2; }
if tmux -S "$D/tmux" has-session -t k11_four17 2>/dev/null; then echo "REFUSED: session exists"; exit 2; fi
base32 -d > ALLOW_17.txt <<'PAYLOAD'
@@PUT@@
PAYLOAD
echo "@@SHA@@  ALLOW_17.txt" | sha256sum -c -
# the owner's condition: the weight must be the one the original N2 06 job recorded and the one the formal 06 ledger recorded, or nothing runs
cat > code/weight17.py <<'PY'
import hashlib, json, re, sqlite3, sys
from pathlib import Path
M = Path('/mnt/disk1/thsxw'); J, E, W = M / 'cl1180_ndpnet_n1zero243', M / 'ndpnet_densetnt_evalprep_20261203', M / 'cl1167_ndpnet_repeat243/weights/20261006'
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def recorded(p):
    db = sqlite3.connect(f'file:{p}?mode=ro', uri=True); return json.loads(db.execute("SELECT value FROM metadata WHERE key='checkpoint_sha256'").fetchone()[0])
c = json.loads((J / 'switch_n2_06/config_N2_06.json').read_text())['seeds']['20261006']; launch = (E / 'RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh').read_text()
got = H(W / 'epoch32.ckpt'); want = {'N2 06 job, config': c['weight_sha256'], 'N2 06 job, shard 17 file': recorded(J / 'runs/N2_20261006_s17_20261215T131210_a1/N2_0.sqlite'),
     'formal 06, launch script': re.search(r'^CK=([0-9a-f]{64})$', launch, re.M).group(1), 'formal 06, receipt': json.loads((E / 'ledger_ndpnet_20261006/receipt.json').read_text())['checkpoint_sha256'], 'formal 06, ledger': recorded(E / 'ledger_ndpnet_20261006/predictions.sqlite')}
print('WEIGHT_FILE', got)
for k, v in want.items(): print('RECORD', k, v, 'SAME' if v == got else 'DIFFERENT')
t = H(W / 'training_config.json'); same_t = f"'{t}' \"$N/training_config.json\"" in launch; print('TRAINING_CONFIG', t, 'SAME' if same_t else 'DIFFERENT', 'as in the formal launch script')
good = c['weight'] == str(W / 'epoch32.ckpt') and all(v == got for v in want.values()) and same_t; print('WEIGHT17', 'PASS' if good else 'FAIL'); sys.exit(0 if good else 3)
PY
"$PY" -I -B code/weight17.py | tee weight17.log
tail -1 weight17.log | grep -qx 'WEIGHT17 PASS' || { echo "REFUSED: the weight is not the recorded one, nothing started"; exit 3; }
cat > chain17.sh <<'CHAIN'
D=/mnt/disk1/thsxw/k11_ndp_fourwin_20261219
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $D
step() { echo "$(date -Is) $*" >> chain.log; }
step CHAIN17_START
$PY -B code/run4.py $D s17 > s17.log 2>&1; rc=$?
tail -1 s17.log >> chain.log; step "CHAIN17_END rc=$rc"
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_four17 -c "$D" "bash $D/chain17.sh"
sleep 4
tail -2 chain.log; cut -c1-300 s17.log
date -Is
'''.replace('@@PUT@@', put).replace('@@SHA@@', hashlib.sha256(b).hexdigest())
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / 'start17_01.sh').open('x', newline='\n', encoding='utf-8').write(text); print(hashlib.sha256(text.encode()).hexdigest(), 'start17_01.sh')
