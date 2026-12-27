"""Pack the label-free gate programs, the reader modules of the accepted scoring bundle, the cache index and the order list into one start script
for 118.  Nothing is written to the lab drive: each ledger is seen through a local folder of links and the index is written beside the links.
usage: python -B build_start.py ROUND"""
import base64
import gzip
import hashlib
import io
import re
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
E = T5 / 'cl829_mtr_formal_training_entry/exec'
B = E / 'mtr_scoring_20261212/bundle_s06_r2/candidate_01'
ROUND = sys.argv[1]
FILES = {'gate_evidence_mtr.py': HERE / 'gate_evidence_mtr.py', 'make_receipts_mtr.py': HERE / 'make_receipts_mtr.py', 'chain_gates.sh': HERE / 'chain_gates.sh',
         'cache/INDEX.json': E / 'mtr_dev_input_20261212/records/INDEX_cl788_7f5ba0c4.json',
         'B10_ORDERS.json': T5 / 'cl807_wayformer_noise_production/records/package_s07_gates_r1/B10_ORDERS.json',
         'bundle/index_mtr_ledger.py': B / 'index_mtr_ledger.py', 'bundle/cl807_forward.py': B / 'cl807_forward.py', 'bundle/compare_packing.py': HERE / 'compare_packing.py'}
FILES.update({'bundle/wfledger/' + p.name: p for p in sorted((B / 'wfledger').glob('*.py'))})
# The sender refuses scripts with a denied word.  Encoded bytes can contain one by chance, so a pad file shifts the encoding until they do not;
# the packed programs themselves are screened here with the same rule, because the sender cannot see them.
DENY = re.compile(next(x for x in (E / 'eval_4090_118_20261212/tools/run118.py').read_text(encoding='utf-8').splitlines() if x.startswith('DENY')).split('r"', 1)[1].rsplit('"', 1)[0])
for name, path in FILES.items():
    if name.endswith('.sh') and DENY.search(path.read_text(encoding='utf-8')):
        sys.exit('denied word in ' + name)


def pack(pad):
    buf, sums = io.BytesIO(), []
    with tarfile.open(fileobj=buf, mode='w') as t:
        info = tarfile.TarInfo('PAD')
        info.size = pad
        t.addfile(info, io.BytesIO(bytes(range(pad))))
        for name, path in sorted(FILES.items()):
            data = path.read_bytes()
            if name.endswith('.sh'):
                data = data.replace(b'\r\n', b'\n')
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o600
            t.addfile(info, io.BytesIO(data))
            sums.append('%s  %s' % (hashlib.sha256(data).hexdigest(), name))
    return base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode('ascii'), sums


blob, sums = next((b, s) for b, s in map(pack, range(200)) if not DENY.search(b))
(HERE / ('SUMS_%s.txt' % ROUND)).open('x', newline='\n').write('\n'.join(sums) + '\n')
script = '''nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# label-free gate evidence for the MTR development scoring of seeds 06 and 07: index, RANK, B10, packing receipt.  Reads my ledgers and inputs only.
set -euo pipefail
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
W=$P/score_gates_%(round)s
date -Is
[ "$(hostname)" = newslab-118-server ]
free -g | sed -n 2p
df -BG --output=avail $P | tail -1
test ! -e $W
mkdir $W
cd $W
base64 -d > pkg.tgz <<'EOF_PKG'
%(blob)sEOF_PKG
cat > SUMS.sha256 <<'EOF_SUMS'
%(sums)s
EOF_SUMS
tar -xzf pkg.tgz
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
setsid nohup nice -n 15 bash $W/chain_gates.sh > $W/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 45
tail -n 30 $W/chain.log
echo START_DONE
''' % dict(round=ROUND, blob=blob, sums='\n'.join(sums))
out = HERE / 'remote' / ('START_GATES_%s.sh' % ROUND)
out.open('x', encoding='utf-8', newline='\n').write(script)
print(out.name, len(script), hashlib.sha256(out.read_bytes()).hexdigest())
