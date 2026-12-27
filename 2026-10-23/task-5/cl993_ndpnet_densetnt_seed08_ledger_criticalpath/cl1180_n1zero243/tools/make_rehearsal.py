"""CL1180: rehearsal on 243 of the four start/stop scripts themselves, against a stand-in job folder (stand-in forward and checks, no card). The scripts are the delivered ones with three words replaced: job folder, tmux session name, SUMS digest. New file only."""
import base64, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; J = '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'; K = J + '/tests/t04/job'; S = hashlib.sha256((H / 'outputs/SUMS_03').read_bytes()).hexdigest(); parts = []
for n in ('arm243_n1_01', 'yield243_n1_01', 'again243_n1_01', 'progress243_n1_01'):
    t = (H / f'scripts/{n}.sh').read_bytes().decode(); assert f'J={J}' in t; t = t.replace(f'J={J}', f'J={K}').replace('cl1180_n1', 'cl1180_reh').replace(S, '@S@')
    parts.append(f"base64 -d > $T/{n}.sh <<'B64'\n{base64.encodebytes(t.encode()).decode()}B64\n")
body = f'''nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 rehearsal on 243 of arm, yield, again and progress with stand-in programs; CPU, no card, writes only under tests/t04
set -eu
J={J}; T=$J/tests/t04; K=$T/job; O=$J/tests/t02/standin/yield_later; test -e $T && {{ echo REFUSED_exists; exit 1; }}; mkdir -p $K/s0 $K/trial; cp -r $O/code $O/shards $O/free $O/repeat.log $O/r.json $K/
sed "s#$O#$K#g" $O/smi > $K/smi; chmod 755 $K/smi; sed "s#$O#$K#g" $O/config.json > $K/code/config_N1.json; echo '{{"window_s": 1.5, "check_s": 1, "speed": {{"1": 1.0, "2": 1.6, "3": 1.5}}}}' > $K/standin.json
for s in 20261006 20261007 20261008; do echo $s > $K/s0/formal_s0_$s.npz; echo "{{\\"seed\\": $s, \\"windows\\": 5858, \\"npz_sha256\\": \\"$(sha256sum < $K/s0/formal_s0_$s.npz | cut -d' ' -f1)\\"}}" > $K/s0/formal_s0_$s.json; done
(cd $K; sha256sum code/*.py code/config_N1.json shards/* > SUMS); D=$(sha256sum < $K/SUMS | cut -d' ' -f1)
{"".join(parts)}for f in $T/*.sh; do sed -i "s/@S@/$D/" $f; done
set +e; r() {{ echo "== $1 ($2)"; bash $T/$1.sh; echo "EXIT $?"; }}
r arm243_n1_01 "no trial result: must refuse"; echo "x TRIAL_END rc=0" > $K/trial/trial.log; cp $K/SUMS $T/SUMS_good; echo "0  x" >> $K/SUMS; r arm243_n1_01 "other SUMS: must refuse"; cp $T/SUMS_good $K/SUMS
r arm243_n1_01 "must start"; r arm243_n1_01 "second time: must refuse"; r progress243_n1_01 "must print"; r yield243_n1_01 "must end the job"; for i in $(seq 40); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; sleep 1; tail -1 $K/job_N1.log
r again243_n1_01 "must go on"; for i in $(seq 90); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; tail -1 $K/job_N1.log; echo "done $(ls $K/done | wc -l) of 12 starts $(grep -c ' SHARD_START ' $K/job_N1.log)"; ls $K | grep YIELD; tmux ls
'''
(H / 'scripts/rehearse243_01.sh').open('xb').write(body.encode()); print(hashlib.sha256(body.encode()).hexdigest())
