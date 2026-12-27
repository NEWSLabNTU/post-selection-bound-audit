nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
Q=/home/thsxw/mtr_eval_118_20261212/prod_r1/chain_r3
umask 077
date -Is
mkdir -p $Q/check
cat > $Q/check/check_release.py <<'EOF_PY'
"""Read-only: which ledger variants of the queue does the rule of chain118.py itself accept as released.  Runs on 118, takes no lock, writes nothing.
usage: python3 -B check_release.py CHAIN_FOLDER"""
import json
import sys
from pathlib import Path

Q = Path(sys.argv[1])
sys.path.insert(0, str(Q / 'tools'))
import chain118  # noqa: E402

q = json.loads((Q / 'QUEUE_S06.json').read_bytes())
good = total = 0
for t in q['tasks']:
    for lane, v in sorted(t['on'].items()):
        if t['kind'] != 'ledger':
            continue
        ok, why = chain118.Lane.released(None, v)
        job = chain118.sha_file(v['job']) == v['job_sha256']
        total += 1
        good += ok and job
        print('RELEASED' if ok and job else 'NOT', t['name'], lane, v['job_sha256'], why or '', 'needs', ' '.join(v['needs']))
print('RELEASE_CHECK %s %d/%d' % ('PASS' if good == total == 12 else 'FAIL', good, total))
EOF_PY
echo "3c35416ff183dc9301eafe02bd847722f8cfcc4197a32446c04a7aadc561c811  $Q/check/check_release.py" | sha256sum -c
python3 -B $Q/check/check_release.py $Q
ls $Q/../release
tmux ls
for x in gpu1 gpu0 cpu; do tail -n 1 $Q/state/$x.log | cut -c1-200; done
grep '"event": "progress"' $Q/../log/prod_s06_gpu1/prod_formal_s06.out | tail -n 4
cat $Q/../log/prod_s06_gpu1/chain.log
date -Is
echo CHECK_DONE
