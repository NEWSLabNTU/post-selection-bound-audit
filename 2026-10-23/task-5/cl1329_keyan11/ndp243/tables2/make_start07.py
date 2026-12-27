# -*- coding: utf-8 -*-
"""PC only. Writes start07_01.sh from a saved ruling of the owner about the folder of the formal 07 ledger; without that folder in the ruling nothing is written. usage: python -I -B make_start07.py <T5> <ruling file on the PC>"""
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
grep -q 'LEDGER 20261007 rc=0' chain.log || { echo "REFUSED: the first reading of 07 has not ended well"; exit 2; }
test ! -e ALLOW_07.txt; test ! -e out/ledger_20261007_full.json; test ! -e chain07.sh
base32 -d > ALLOW_07.txt <<'PAYLOAD'
@@PUT@@
PAYLOAD
echo "@@SHA@@  ALLOW_07.txt" | sha256sum -c -
cat > chain07.sh <<'CHAIN'
nice -n 10 ionice -c 2 -n 7 $1/venv/bin/python -B code/tables5.py ledger 20261007 out/ledger_20261007_full.json 8 > ledger_20261007_full.log 2>&1
rc=$?
echo "$(date -Is) LEDGER07_FULL rc=$rc" >> chain.log
CHAIN
tmux -S "$D/tmux" new-session -d -s k11_tables07 -c "$D" "bash $D/chain07.sh $E"
sleep 30
tail -3 ledger_20261007_full.log
date -Is
'''.replace('@@PUT@@', put).replace('@@SHA@@', hashlib.sha256(b).hexdigest())
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
assert not ssh_log.DENY.search(text) and not ssh_log.RM.findall(text), 'word filter'
(D / 'start07_01.sh').open('x', newline='\n', encoding='utf-8').write(text); print(hashlib.sha256(text.encode()).hexdigest(), 'start07_01.sh')
