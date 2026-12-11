# CL286 s22: read-only look at the WOMD seed-20261008 v2 training logs. Changes nothing.
D=/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2
date -Ins
ls -la $D $D/logs | cut -c1-200
echo "=== stdout size/lines"; wc -lc $D/logs/*.stdout $D/logs/*.stderr
echo "=== epoch-ish lines (stdout)"; grep -naiE 'epoch' $D/logs/womd-s20261008-v2.stdout | grep -viE 'it/s\]|%\|' | tail -n 60 | cut -c1-300
echo "=== epoch-ish lines (stderr, no tqdm)"; tr '\r' '\n' < $D/logs/womd-s20261008-v2.stderr | grep -aiE 'epoch' | grep -avE '[0-9]+%\|' | tail -n 40 | cut -c1-300
echo "=== stdout tail"; tail -n 25 $D/logs/womd-s20261008-v2.stdout | cut -c1-300
echo "=== stderr tail"; tr '\r' '\n' < $D/logs/womd-s20261008-v2.stderr | tail -n 8 | cut -c1-300
echo "=== config"; python3 -c "import json;c=json.load(open('$D/configs/womd-s20261008-v2.json'));print({k:c[k] for k in c if any(s in k.lower() for s in ('dir','path','out','ckpt','epoch','batch','device','gpu','save'))})" 2>&1 | cut -c1-1500
echo === end
