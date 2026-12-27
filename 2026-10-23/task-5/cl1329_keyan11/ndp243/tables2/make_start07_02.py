# -*- coding: utf-8 -*-
"""PC only. Supersedes make_start07.py (never run): the owner's condition is checked first. Writes start07_02.sh from the saved ruling; without the folder in the ruling nothing is written.
usage: python -I -B make_start07_02.py <T5> <ruling file on the PC>"""
import base64, hashlib, sys
from pathlib import Path
D, T, b = Path(__file__).resolve().parent, Path(sys.argv[1]), Path(sys.argv[2]).read_bytes(); folder = '/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007'
assert folder in b.decode('utf-8'), 'the ruling does not name the folder'
b32 = base64.b32encode(b).decode(); put = '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120))
text = r'''# 243, research 11: table one over the whole formal 07 ledger (6f176f41, section 2), after the owner allowed the read of its folder. CPU, read-only input, own folder only.
set -eu
umask 077
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 TMPDIR=$D/out
date -Is
cd "$D"
sha256sum -c SUMS
test ! -e ALLOW_07.txt; test ! -e code/weight07.py; test ! -e out/ledger_20261007_full.json; test ! -e chain07.sh
# the condition of the owner: the weight the 07 ledger records must be the one the zero-amplitude job's config records for 07, or nothing more is read
cat > code/weight07.py <<'PY'
import json, sqlite3, sys
from pathlib import Path
J = Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'); L = Path('@@FOLDER@@')
c = json.loads((J / 'code/config_N1_02.json').read_text())['seeds']['20261007']; want = c['weight_sha256']
db = sqlite3.connect(f'file:{L}/predictions.sqlite?mode=ro', uri=True); m = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}; r = json.loads((L / 'receipt.json').read_text())
got = {'ledger metadata': m['checkpoint_sha256'], 'ledger receipt': r['checkpoint_sha256']}
print('CONFIG N1 07', want, 'ledger folder in the config is this one', c['formal'] == str(L))
for k, v in got.items(): print('RECORD', k, v, 'SAME' if v == want else 'DIFFERENT')
good = all(v == want for v in got.values()) and c['formal'] == str(L) and m['seed'] == r['seed'] == 20261007
print('WEIGHT07', 'PASS' if good else 'FAIL', 'seed', m['seed']); sys.exit(0 if good else 3)
PY
"$E/venv/bin/python" -I -B code/weight07.py > weight07.log 2>&1 || { cat weight07.log; echo "STOPPED: the weight condition is not met, the ledger is not read"; exit 3; }
cat weight07.log
tail -2 chain.log
base32 -d > ALLOW_07.part <<'PAYLOAD'
@@PUT@@
PAYLOAD
echo "@@SHA@@  ALLOW_07.part" | sha256sum -c -
if [ ! -e ledger_20261007.log ]; then
  mv ALLOW_07.part ALLOW_07.txt
  echo "$(date -Is) ALLOW_07 placed before the chain reached 07: the chain reads the whole ledger" >> chain.log
else
  mv ALLOW_07.part ALLOW_07.txt
  cat > chain07.sh <<'CHAIN'
nice -n 10 ionice -c 2 -n 7 $1/venv/bin/python -B code/tables5.py ledger 20261007 out/ledger_20261007_full.json 8 > ledger_20261007_full.log 2>&1
rc=$?
echo "$(date -Is) LEDGER07_FULL rc=$rc" >> chain.log
CHAIN
  tmux -S "$D/tmux" new-session -d -s k11_tables07 -c "$D" "bash $D/chain07.sh $E"
fi
tail -2 chain.log
date -Is
'''.replace('@@PUT@@', put).replace('@@SHA@@', hashlib.sha256(b).hexdigest()).replace('@@FOLDER@@', folder)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / 'start07_02.sh').open('x', newline='\n', encoding='utf-8').write(text); print(hashlib.sha256(text.encode()).hexdigest(), 'start07_02.sh')
