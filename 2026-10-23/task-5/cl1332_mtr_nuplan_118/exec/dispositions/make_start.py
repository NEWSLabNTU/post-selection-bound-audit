import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent
S = H.parent / 'scoring_prelaunch'
C = {k: S / ('r3/bundle_s%s/candidate_01' % k) for k in ('06', '07')}
files = {'dispositions.py': H / 'dispositions.py', 'make_receipts_mtr.py': S / 'b10_candidate/make_receipts_mtr.py'}
for k, c in C.items():
    for p in sorted(c.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts:
            files['b%s/%s' % (k, p.relative_to(c).as_posix())] = p
sha = lambda b: hashlib.sha256(b).hexdigest()
import io, tarfile, gzip
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for n, p in files.items():
        i = tarfile.TarInfo(n)
        i.size = p.stat().st_size
        t.addfile(i, io.BytesIO(p.read_bytes()))
packed = gzip.compress(buf.getvalue(), mtime=0)
text = packed.hex()
body = '''nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# label-free; processor only
set -uo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
mkdir $G/dispositions_r1 || exit 5
cd $G/dispositions_r1
xxd -r -p > pack.tar.gz <<'EOF_B'
@HEX@
EOF_B
echo "@PSHA@  pack.tar.gz" | sha256sum -c --quiet || exit 6
tar -xzf pack.tar.gz
sha256sum -c --quiet <<'EOF_S' || exit 6
@SUMS@EOF_S
echo FILES_OK
rec() { $PY -B make_receipts_mtr.py b$1 $G/view/prod_formal_s$1/index $2 $G/rank_s$1.json $G/b10_s$1 receipts_s$1 > receipts_s$1.txt 2>&1; }
rec 06 dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed & rec 07 cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0 & wait
cat receipts_s06.txt receipts_s07.txt | tail -n 6
dis() { $PY -B dispositions.py 202610$1 b$1 $G/view/prod_formal_s$1/index receipts_s$1 $G/near_r1/J2_s$1.json $G/cause_r1/cause_s$1/SUMMARY.json $G/packing_s$1 $P/cause_full_s$1/JUDGE_FULL.out receipts_s$2 out_s$1 > disp_s$1.txt 2>&1; }
dis 06 07 & dis 07 06 & wait
cat disp_s06.txt disp_s07.txt
for s in 06 07; do for f in receipts_s$s/RANK.json receipts_s$s/B10.json out_s$s/*.json; do echo "HEX $f $(xxd -p $f | tr -d '\\n')"; done; done
echo START_END
'''
out = H / 'START_DISPOSITIONS_r1.sh'
s = body.replace('@HEX@', '\n'.join(text[i:i + 120] for i in range(0, len(text), 120))).replace('@PSHA@', sha(packed)).replace('@SUMS@', ''.join('%s  %s\n' % (sha(p.read_bytes()), n) for n, p in files.items()))
out.open('x', encoding='utf-8', newline='\n').write(s)
print(sha(s.encode()), out.name, len(s))
