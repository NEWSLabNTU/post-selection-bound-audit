nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
# label-free: both packings of seeds 06 and 07 on CPU; first the accepted serial function and the parallel one on the same 24 windows, byte for byte
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
cd $G
free -g | sed -n 2p
test ! -e packing_s06; test ! -e packing_s07
mkdir packing_r1
cat > packing_r1/packing_parallel.py <<'EOF_F'
"""The two packings of one seed compared with the accepted functions (wfledger.packing.compare_window, Ledger.read_predictions), several windows at a time.
Same checks, same files, same bytes as wfledger.packing.compare_ledgers; only the windows are read by a pool of processes and written in the registered order.
usage: PYTHONPATH=bundle python -B packing_parallel.py FORMAL_INDEX FORMAL_SHA CERT_INDEX CERT_SHA DESTINATION(new) WORKERS [LIMIT]   CPU only; opens no label."""
import gc
import json
import sys
import time
from multiprocessing import get_context
from pathlib import Path

from wfledger import packing as K
from wfledger.ledger import Ledger
from wfledger.storage import canonical, file_sha, json_new

IDENTITY = ('window_id', 'key', 'vehicle_day', 'slot_ids', 'candidate_ids', 'actions', 'input_sha256')
FORMAL = CERTIFICATE = None


def one(i):
    left, right = FORMAL.windows[i], CERTIFICATE.windows[i]
    if any(left[k] != right[k] for k in IDENTITY):
        raise ValueError('paired window or action identity differs')
    out, flips, maximum = [], 0, 0.0
    for identity, input_hash, row in zip(left['actions'], left['input_sha256'], K.compare_window(FORMAL.read_predictions(left), CERTIFICATE.read_predictions(right))):
        out.append(dict(window_id=left['window_id'], action=identity, input_sha256=input_hash, **row))
        flips += row['top1_flip']
        maximum = max(row['max_xy_mm'], maximum)
    return i, b''.join(canonical(x) + b'\n' for x in out), len(out), flips, maximum


def main(v):
    global FORMAL, CERTIFICATE
    t0 = time.time()
    if Path(v[0]).resolve() == Path(v[2]).resolve():
        raise ValueError('formal and certificate must use distinct ledger roots')
    FORMAL, CERTIFICATE = Ledger(v[0], v[1]), Ledger(v[2], v[3])
    common = ('model', 'cache_sha256', 'code_sha256', 'K', 'slots', 'store')
    if FORMAL.header['packing'] != 'formal' or CERTIFICATE.header['packing'] != 'certificate' or any(FORMAL.header[x] != CERTIFICATE.header[x] for x in common):
        raise ValueError('paired ledger identities or roles differ')
    if len(FORMAL.windows) != len(CERTIFICATE.windows):
        raise ValueError('paired window counts differ')
    dest, n = Path(v[4]), int(v[6]) if len(v) > 6 else len(FORMAL.windows)
    dest.mkdir()
    gc.freeze()
    path, flips, count, maximum = dest / 'DIFFERENCES.jsonl', 0, 0, 0.0
    with open(path, 'xb') as f, get_context('fork' if sys.platform != 'win32' else 'spawn').Pool(int(v[5])) as pool:
        for i, raw, a, b, c in pool.imap(one, range(n), chunksize=1):
            f.write(raw)
            count, flips, maximum = count + a, flips + b, max(maximum, c)
            if i % 100 == 99:
                print(json.dumps(dict(windows=i + 1, seconds=round(time.time() - t0, 1))), flush=True)
    receipt = dict(schema='cl787-packing-v1', formal_sha256=v[1], certificate_sha256=v[3], differences_sha256=file_sha(path), status=K.coordinate_status(maximum), max_xy_mm=maximum,
                   top1_flips=flips, actions=count)
    json_new(dest / 'RECEIPT.json', receipt)
    print('PACKING', json.dumps(dict(receipt, receipt_sha256=file_sha(dest / 'RECEIPT.json'), windows=n, seconds=round(time.time() - t0, 1)), sort_keys=True), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
EOF_F
echo '88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86  packing_r1/packing_parallel.py' | sha256sum -c --quiet
cat > packing_r1/test_packing_parallel.py <<'EOF_F'
"""On real windows: the accepted serial comparison and packing_parallel.py give the same bytes; a wrong pair is refused.
usage: PYTHONPATH=bundle python -B test_packing_parallel.py FORMAL_INDEX FSHA CERT_INDEX CSHA OTHER_CERT_INDEX OSHA NEW_DIR"""
import hashlib
import sys
from pathlib import Path

import packing_parallel as par
from wfledger import packing as K

N, v, out = 24, sys.argv[1:7], Path(sys.argv[7])
out.mkdir()
Whole = K.Ledger


class First(Whole):
    def __init__(self, *a):
        super().__init__(*a)
        self.windows = self.windows[:N]


K.Ledger = First
K.compare_ledgers(v[0], v[1], v[2], v[3], out / 'serial')
K.Ledger = Whole
par.main([v[0], v[1], v[2], v[3], str(out / 'parallel'), '8', str(N)])
same = all((out / 'serial' / f).read_bytes() == (out / 'parallel' / f).read_bytes() for f in ('DIFFERENCES.jsonl', 'RECEIPT.json'))
refused = 0
for bad in ([v[0], v[1], v[4], v[5]], [v[2], v[3], v[0], v[1]]):
    try:
        par.main([*bad, str(out / 'must_not_exist'), '2', '2'])
    except ValueError:
        refused += 1
ok = same and refused == 2 and not (out / 'must_not_exist').exists()
print('PACKING_TEST', 'PASS' if ok else 'FAIL', 'same bytes', same, 'refused', refused, 'of 2', hashlib.sha256((out / 'parallel/DIFFERENCES.jsonl').read_bytes()).hexdigest(), flush=True)
sys.exit(0 if ok else 3)
EOF_F
echo 'b7672ece83198998c5a9e7f98e9fdc36c8acd4eea08945cf1da2477e533da0e6  packing_r1/test_packing_parallel.py' | sha256sum -c --quiet
cat > packing_r1/run.sh <<'EOF_R'
set -u
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
export PYTHONPATH=$PWD/bundle:$PWD/packing_r1 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
PY=/home/thsxw/cl820/cl823/venv/bin/python
F6="view/prod_formal_s06/index dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed"; C6="view/prod_certificate_s06/index a133360fe8ad7760cacccb75037f12e82f98b1c381e6ffb231e5a0e916e09487"
F7="view/prod_formal_s07/index cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0"; C7="view/prod_certificate_s07/index 52259727145f76aafa0abeec19a40245b5d3c7a91545421cde0b55ea59048615"
echo "$(date -Is) test start"
nice -n 10 $PY -B packing_r1/test_packing_parallel.py $F6 $C6 $C7 packing_r1/test || { echo "$(date -Is) TEST_FAILED, nothing else runs"; exit 3; }
echo "$(date -Is) test done"
nice -n 10 $PY -B packing_r1/packing_parallel.py $F6 $C6 packing_s06 12 > packing_r1/s06.out 2> packing_r1/s06.err & A=$!
nice -n 10 $PY -B packing_r1/packing_parallel.py $F7 $C7 packing_s07 12 > packing_r1/s07.out 2> packing_r1/s07.err & Z=$!
wait $A; echo "$(date -Is) packing 06 rc $?"
wait $Z; echo "$(date -Is) packing 07 rc $?"
echo PACKING_END
EOF_R
setsid nohup bash packing_r1/run.sh > packing_r1/run.log 2>&1 < /dev/null &
sleep 45
cat packing_r1/run.log; free -g | sed -n 2p
echo START_DONE
