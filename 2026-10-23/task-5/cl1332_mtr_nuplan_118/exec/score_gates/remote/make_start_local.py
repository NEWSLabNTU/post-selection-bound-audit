"""Pack prep_local.py and chain_local.sh into one start script for run118.py; the packed text is screened for the words that tool refuses."""
import base64, hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
files = {n: (H.parent / n).read_bytes() for n in ('prep_local.py', 'chain_local.sh')}
BAD = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|mv|docker)\b')
out = ['nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader',
       '# label-free: local copies of the two checkpoints (digest checked), then the seed-07 slot-order check and both cause checks',
       'set -euo pipefail', 'umask 077', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'G=$P/score_gates_r2', 'W=$G/local_r1', 'PY=/home/thsxw/cl820/cl823/venv/bin/python',
       'date -Is', '[ "$(hostname)" = newslab-118-server ]', 'test ! -e $W', 'mkdir $W', 'cd $W', 'df -B1 --output=avail $W | tail -n 1']
for n, b in files.items():
    text = b.decode('utf-8')
    assert "EOF_F" not in text
    out += ["cat > %s <<'EOF_F'" % n, text.rstrip('\n'), 'EOF_F']
out += ["cat > SUMS.sha256 <<'EOF_S'"] + ['%s  %s' % (hashlib.sha256(b).hexdigest(), n) for n, b in files.items()] + ['EOF_S', 'sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK',
       '$PY -B prep_local.py 07 $P/jobs/checks_gpu1_s07/gpu1_cert_off_s07.json 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276 $W &',
       'A=$!',
       '$PY -B prep_local.py 06 $P/jobs/checks_gpu1/gpu1_cert_off_s06.json caceea624ada5202ac048efac40a7f6bab20d540462d265af012f635a471cdd8 $W',
       'wait $A',
       'setsid nohup nice -n 15 bash $W/chain_local.sh > $W/chain.log 2>&1 < /dev/null &', 'echo "CHAIN_PID $!"', 'sleep 5', 'cat $W/chain.log', 'date -Is', 'echo START_DONE']
text = '\n'.join(out) + '\n'
hit = BAD.findall(text)
if hit:
    sys.exit('refused words: %s' % hit)
with open(H / sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(sys.argv[1], hashlib.sha256(text.encode()).hexdigest())
