nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 on 243: hangs up the NDPNet zero-amplitude N2 job without O (entry r5, seeds 06 07 08, 48 shards each, 3,150,786 forwards per seed; PREPARED ONLY, not to be run before its own approval) in tmux cl1180_n2. It starts by itself when the conditions of CL1180 section 4 hold. No labels, zero amplitude, nothing deleted, nobody stopped.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; S=505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1
test "$(sha256sum < $J/SUMS | cut -d' ' -f1)" = "$S" || { echo "REFUSED: SUMS is not the approved one"; exit 1; }; (cd $J; sha256sum -c --quiet SUMS) || { echo "REFUSED: a program differs"; exit 1; }; echo SUMS_OK
if tmux has-session -t "=cl1180_n2" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi; test -e $J/job_N2.log && { echo "REFUSED: armed before, use again243_n2"; exit 1; }
for s in 20261006 20261007 20261008; do python3 -B - $J/s0/formal_s0_$s <<'PY'
import hashlib, json, sys
d = json.load(open(sys.argv[1] + '.json')); assert hashlib.sha256(open(sys.argv[1] + '.npz', 'rb').read()).hexdigest() == d['npz_sha256'] and d['windows'] == 5858; print('S0_FILE_OK', d['seed'], d['npz_sha256'])
PY
done
grep -q ' TRIAL_END rc=0' $J/trial/trial.log || { echo "REFUSED: the two-window card trial has not passed"; exit 1; }
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; $A/venv/bin/python -B $J/code/runner.py $J/code/config_N2.json check
tmux new-session -d -s cl1180_n2 "$A/venv/bin/python -B $J/code/runner.py $J/code/config_N2.json >> $J/job_N2.log 2>&1"; sleep 15; tmux ls; cat $J/job_N2.log; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
