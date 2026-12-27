# -*- coding: utf-8 -*-
import hashlib, io, tarfile
from pathlib import Path
H = Path(__file__).resolve().parent; T5 = H.parents[3]
sha = lambda b: hashlib.sha256(b).hexdigest()
rec = (T5 / 'cl_mainline_mtr_nuplan_sign_20261226/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md').read_bytes()
words = (T5 / 'cl1347_coordinator_20261226/OWNER_SIGN_TWO_SENTENCES_FSTAT_7B_1045_20261226.txt').read_bytes()
jud = (T5 / 'cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md').read_bytes()
R, W, J = '3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775', '57a982ece3f33a85be36f7c7532f423aec3cd1cfec83b4e8c19d8593d8a5deed', 'a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d'
assert (sha(rec), sha(words), sha(jud)) == (R, W, J)
data = {'SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md': rec, 'OWNER_WORDS.txt': words, 'JUDGEMENT.md': jud}
for n in ('fill_signatures.py', 'check_signed.py', 'ACCEPTANCE_PLAN_SIGN.md', 'ACCEPTANCE_PLAN_SIGN_REAL.md', 'PRE_RUN_SHA_sign_real.txt'): data[n] = (H / n).read_bytes()
for line in data['PRE_RUN_SHA_sign_real.txt'].decode().splitlines():
    d, n = line.split(' *'); assert sha(data[n]) == d, n
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz') as t:
    for k, b in sorted(data.items()):
        i = tarfile.TarInfo('in/' + k); i.size = len(b); i.mode = 0o444; t.addfile(i, io.BytesIO(b))
p = buf.getvalue(); hx = '\n'.join(p.hex()[i:i + 120] for i in range(0, 2 * len(p), 120))
s = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
umask 077
[ "$(df -BG --output=avail /home | tail -1 | tr -dc 0-9)" -ge 231 ] || { echo "REFUSED: space"; exit 7; }
W=/home/thsxw/cl829_mtr_scoring/site_20261225; D=$W/sign_real_20261226
test ! -e $D || { echo "REFUSED: $D exists"; exit 8; }
mkdir $D && cd $D || exit 9
xxd -r -p > pack.tar.gz <<'EOF_P'
@HEX@
EOF_P
echo "@PSHA@  pack.tar.gz" | sha256sum -c --quiet || exit 10
tar -xzf pack.tar.gz
cat > SUMS <<'EOF_S'
@SUMS@EOF_S
sha256sum -c --quiet SUMS || exit 11
cat > run.sh <<'EOF_R'
W0=/home/thsxw/cl829_mtr_scoring; W=$W0/site_20261225; D=$W/sign_real_20261226
export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
fill() {  # seed other
  B=$W/r3/bundle_s$1/candidate_01
  PYTHONPATH=$B:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code $PY -B in/fill_signatures.py 202610$1 $B $W/disp_r2/out_s$1 $W/disp_r2/real/s$1/B10.json $W/disp_r2/real/s$2/B10.json \\
    $W0/rehearsal_s$1/r3_full/packing/RECEIPT.json $W0/rehearsal_s$2/r3_full/packing/RECEIPT.json $D/in/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md @R@ $D/in/OWNER_WORDS.txt @W@ $D/in/JUDGEMENT.md @J@ $D/signed_s$1 2>&1
  echo "RC fill $1 $?"
}
chk() {
  B=$W/r3/bundle_s$1/candidate_01
  PYTHONPATH=$B:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code $PY -B in/check_signed.py 202610$1 $B $W/disp_r2/out_s$1 $D/signed_s$1 $D/signed_s$2 $W/sign_trial/good_s$1 $W/disp_r2/real/s$1 \\
    $W0/rehearsal_s$1/r3_full/packing/RECEIPT.json $W0/ledgers_20261225/prod_formal_s$1/index $D/in/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md $D/must_refuse_s$1 2>&1
  echo "RC check $1 $?"
}
fill 06 07 > fill_s06.log & fill 07 06 > fill_s07.log & wait
if grep -q "^RC fill 06 0$" fill_s06.log && grep -q "^RC fill 07 0$" fill_s07.log; then
  chk 06 07 > check_s06.log & chk 07 06 > check_s07.log & wait
else echo "FILL FAILED, no check" > check_s06.log; fi
echo done > END
EOF_R
setsid nohup ionice -c 2 -n 7 taskset -c 0-7 nice -n 19 bash run.sh > run.log 2>&1 < /dev/null &
echo "PID $!"
for i in $(seq 1 20); do [ -e END ] && break; sleep 4; done
cat fill_s06.log fill_s07.log; echo ----; cat check_s06.log check_s07.log 2>/dev/null; cat run.log; ls
echo D13_END
'''
for k, v in (('@HEX@', hx), ('@PSHA@', sha(p)), ('@SUMS@', ''.join('%s  in/%s\n' % (sha(b), k) for k, b in sorted(data.items()))), ('@R@', R), ('@W@', W), ('@J@', J)):
    assert v; s = s.replace(k, v)
assert '@' not in s.replace(hx, '')
with open(H.parents[1] / 'site241/remote/d13_sign_real.sh', 'x', encoding='utf-8', newline='\n') as f: f.write(s)
print(len(s), 'written')
