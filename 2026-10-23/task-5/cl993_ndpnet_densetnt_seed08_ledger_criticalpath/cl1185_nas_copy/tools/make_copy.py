"""Correct the source of the recorded digest (the entry's own receipt.json in each run folder; the check files hold none), then build scripts/copy118_01.sh. The program has not run yet."""
import base64, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'code/copy_n1zero.py'; t = p.read_bytes().decode()
for a, b in (("want = {t: json.loads((Z / f'checks/{r.name}.json').read_text()) for t, r in runs.items()}", "want = {t: json.loads((r / 'receipt.json').read_text())['arms']['N1_0'] for t, r in runs.items()}"), ("d == want[t]['file_sha256'] and n == before.st_size", "d == want[t]['sha256'] and n == want[t]['sqlite_bytes'] == before.st_size"), ("'equals the digest recorded with the check'", "'equals the digest the entry recorded'"), ("compared with the digest its check recorded when the shard was made", "compared with the digest the entry recorded in receipt.json when the shard was made")): assert t.count(a) == 1, a; t = t.replace(a, b)
compile(t, 'c', 'exec'); p.write_bytes(t.encode())
s = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1185 section 5 step 1 on 118, tmux cl1185_copy: copies the 36 result files of DenseTNT's zero N1 (29.75 GB) to the new NAS folder cl1077_dense_n1zero118 at no more than 50 MB/s and reads them back. Copies only, nothing is deleted.
set -eu
O=/home/thsxw/dense_main118_20261214/cl1185_copy; L=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203; N=$L/cl1077_dense_n1zero118; test -e $O && {{ echo REFUSED_exists; exit 1; }}; test -e $N && {{ echo REFUSED_nas_exists; exit 1; }}; mkdir $O
test "$(df -B1 --output=avail $L | tail -1 | tr -d ' ')" -ge 100000000000 || {{ echo REFUSED_space; exit 1; }}
base64 -d > $O/copy_n1zero.py <<'B64'
{base64.encodebytes(t.encode()).decode()}B64
echo "{hashlib.sha256(t.encode()).hexdigest()}  $O/copy_n1zero.py" | sha256sum -c
tmux new-session -d -s cl1185_copy "nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B $O/copy_n1zero.py /home/thsxw/dense_n1zero118_20261213 $N $O/records 50 >> $O/copy.log 2>&1"; sleep 45; cat $O/copy.log; tmux ls
'''
(H / 'scripts/copy118_01.sh').open('xb').write(s.encode()); print(hashlib.sha256(t.encode()).hexdigest())
