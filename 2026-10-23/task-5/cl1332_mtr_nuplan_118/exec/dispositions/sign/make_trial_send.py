# -*- coding: utf-8 -*-
import hashlib, io, tarfile
from pathlib import Path
H = Path(__file__).resolve().parent; T5 = H.parents[3]
sha = lambda b: hashlib.sha256(b).hexdigest()
words = (T5 / 'cl1347_coordinator_20261226/OWNER_SIGN_TWO_SENTENCES_FSTAT_7B_1045_20261226.txt').read_bytes()
jud = (T5 / 'cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md').read_bytes()
W, J = sha(words), sha(jud)
assert W == '57a982ece3f33a85be36f7c7532f423aec3cd1cfec83b4e8c19d8593d8a5deed' and J == 'a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d'
fake = ('constructed for the trial of the filler; this is not a signing record\n%s\n%s\n' % (W, J)).encode()
other = ('constructed words without the two sentences\n').encode()
data = {'fill_signatures.py': (H / 'fill_signatures.py').read_bytes(), 'ACCEPTANCE_PLAN_SIGN.md': (H / 'ACCEPTANCE_PLAN_SIGN.md').read_bytes(), 'words.txt': words, 'judgement.md': jud, 'fake_record.md': fake,
        'fake_record_short.md': ('constructed\n%s\n' % J).encode(), 'fake_words.txt': other, 'fake_record_other.md': ('constructed\n%s\n%s\n' % (sha(other), J)).encode()}
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz') as t:
    for k, b in sorted(data.items()):
        i = tarfile.TarInfo('in/' + k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
p = buf.getvalue(); hx = '\n'.join(p.hex()[i:i + 120] for i in range(0, 2 * len(p), 120))
s = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -u
umask 077
[ "$(df -BG --output=avail /home | tail -1 | tr -dc 0-9)" -ge 231 ] || { echo "REFUSED: space"; exit 7; }
W0=/home/thsxw/cl829_mtr_scoring; W=$W0/site_20261225; D=$W/sign_trial
test ! -e $D || exit 8
mkdir $D && cd $D || exit 9
xxd -r -p > pack.tar.gz <<'EOF_P'
%s
EOF_P
echo "%s  pack.tar.gz" | sha256sum -c --quiet || exit 10
tar -xzf pack.tar.gz
cat > SUMS <<'EOF_S'
%sEOF_S
sha256sum -c --quiet SUMS || exit 11
export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
s() { sha256sum "$1" | cut -d" " -f1; }
one() {  # seed other blank record recordsha words wordssha out
  B=$W/r3/bundle_s$1/candidate_01
  PYTHONPATH=$B:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code taskset -c 0-7 nice -n 19 $PY -B in/fill_signatures.py 202610$1 $B $3 $W/disp_r2/real/s$1/B10.json $W/disp_r2/real/s$2/B10.json \\
    $W0/rehearsal_s$1/r3_full/packing/RECEIPT.json $W0/rehearsal_s$2/r3_full/packing/RECEIPT.json $4 $5 $6 $7 $D/in/judgement.md %s $8 --trial 2>&1; echo "RC $1 $8 $?"
}
R=$D/in/fake_record.md; O=$D/in/words.txt; Z=$(printf '0%%.0s' $(seq 64))
one 06 07 $W/disp_r2/out_s06 $R $(s $R) $O %s good_s06 > g6.log &
one 07 06 $W/disp_r2/out_s07 $R $(s $R) $O %s good_s07 > g7.log &
wait
cat g6.log g7.log
echo "--- must refuse"
one 06 07 $W/disp_r2/out_s06 $R $Z $O $(s $O) bad1
one 06 07 $W/disp_r2/out_s06 $R $(s $R) $O $Z bad2
one 06 07 $W/disp_r2/out_s06 $D/in/fake_record_other.md $(s in/fake_record_other.md) $D/in/fake_words.txt $(s in/fake_words.txt) bad3
one 06 07 $W/disp_r2/out_s06 $D/in/fake_record_short.md $(s in/fake_record_short.md) $O $(s $O) bad4
mkdir blank5; for k in ORDER PACKING; do cp good_s06/${k}_OWNER_SIGNED.json blank5/${k}_OWNER_UNSIGNED.json; cp good_s06/${k}_RULING_SIGNED.json blank5/${k}_RULING_UNSIGNED.json; done
one 06 07 $D/blank5 $R $(s $R) $O $(s $O) bad5
ls
echo D12_END
''' % (hx, sha(p), ''.join('%s  in/%s\n' % (sha(b), k) for k, b in sorted(data.items())), J, W, W)
with open(H.parents[1] / 'site241/remote/d12_sign_trial.sh', 'x', encoding='utf-8', newline='\n') as f: f.write(s)
print(len(s))
