nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 on 243: hangs up the NDPNet zero-amplitude N1 job (entry r5, seeds 06 07 08, 48 shards each, 2,996,460 forwards per seed) in tmux cl1180_n1. It starts by itself when the conditions of CL1180 section 4 hold. No labels, zero amplitude, nothing deleted, nobody stopped.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; S=505b1690c35852053f81382453a479aac523da92f510cc2a536fbc255c1e16a1
test "$(sha256sum < $J/SUMS | cut -d' ' -f1)" = "$S" || { echo "REFUSED: SUMS is not the approved one"; exit 1; }; (cd $J; sha256sum -c --quiet SUMS) || { echo "REFUSED: a program differs"; exit 1; }; echo SUMS_OK
echo "17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457  $J/code/config_N1_02.json" | sha256sum -c --quiet || { echo "REFUSED: config_N1_02.json is not the approved one"; exit 1; }
if tmux has-session -t "=cl1180_n1" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi; test -e $J/job_N1.log && { echo "REFUSED: armed before, use again243"; exit 1; }
for s in 20261006 20261007 20261008; do python3 -B - $J/s0/formal_s0_$s <<'PY'
import hashlib, json, sys
d = json.load(open(sys.argv[1] + '.json')); assert hashlib.sha256(open(sys.argv[1] + '.npz', 'rb').read()).hexdigest() == d['npz_sha256'] and d['windows'] == 5858; print('S0_FILE_OK', d['seed'], d['npz_sha256'])
PY
done
grep -q ' TRIAL_END rc=0' $J/trial/trial.log || { echo "REFUSED: the two-window card trial has not passed"; exit 1; }
python3 -B - $J/trial/card_two.json <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); g = d['gate']; print('TRIAL_READING rows', d['rows'], 'expected', d['expected_rows'], 'exit', d['exit'], json.dumps(g), json.dumps(d['negatives']))
assert d['exit'] == 0 and d['rows'] == d['expected_rows'] == 589 and g['over_1e3_rows'] == 0 and g['top_differs_rows'] == 0 and len(d['negatives']) == 7 and set(d['negatives'].values()) == {'fails as required'}, 'REFUSED: the two-window card trial has a reading over the limit'
PY
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; $A/venv/bin/python -B $J/code/runner.py $J/code/config_N1_02.json check
tmux new-session -d -s cl1180_n1 "$A/venv/bin/python -B $J/code/runner.py $J/code/config_N1_02.json >> $J/job_N1.log 2>&1"; sleep 15; tmux ls; cat $J/job_N1.log; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
