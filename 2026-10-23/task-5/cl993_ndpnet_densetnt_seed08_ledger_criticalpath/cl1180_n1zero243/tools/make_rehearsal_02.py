"""CL1185 section 1 step 3: the approved arm script 02 and again script 02 (and my yield and progress scripts) against a stand-in job folder on 243. Replaced in the copies, each place printed: job folder, tmux session name, digest of SUMS, digest of the configuration. Must be seen: configuration digest not the approved one -> refused; a trial reading over the limit -> refused; then a normal start, yield, start again, end. New file only."""
import base64, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; A = H.parents[1] / 'cl1185_approval_243_n1zero_frames_and_118_plan/files'; J = '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'; K = J + '/tests/t05/job'
S = hashlib.sha256((H / 'outputs/SUMS_03').read_bytes()).hexdigest(); C = hashlib.sha256((A / 'config_N1_02.json').read_bytes()).hexdigest(); parts = []
for n, f in (('arm243_n1_02', A), ('again243_n1_02', A), ('yield243_n1_01', H / 'scripts'), ('progress243_n1_01', H / 'scripts')):
    t = (f / f'{n}.sh').read_bytes().decode(); assert f'J={J}' in t
    for what, a, b in (('job folder', f'J={J}', f'J={K}'), ('session name', 'cl1180_n1', 'cl1180_reh'), ('digest of SUMS', S, '@S@'), ('digest of the configuration', C, '@C@')): k = t.count(a); t = t.replace(a, b); print('REPLACED', n, what, 'places', k)
    parts.append(f"base64 -d > $T/{n}.sh <<'B64'\n{base64.encodebytes(t.encode()).decode()}B64\n")
body = f'''nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1185 section 1 step 3 on 243: rehearsal of arm and again, version 02, with stand-in programs; CPU, no card, writes only under tests/t05
set -eu
J={J}; T=$J/tests/t05; K=$T/job; O=$J/tests/t02/standin/yield_later; test -e $T && {{ echo REFUSED_exists; exit 1; }}; mkdir -p $K/s0 $K/trial; cp -r $O/code $O/shards $O/free $O/repeat.log $O/r.json $K/
sed "s#$O#$K#g" $O/smi > $K/smi; chmod 755 $K/smi; grep -o '"other_starter": *"[^"]*"' $O/config.json; sed "s#$O#$K#g" $O/config.json | sed 's/"other_starter": *"[^"]*"/"other_starter": "CL1185_waits_for_no_other_starter"/' > $K/code/config_N1_02.json; grep -o '"other_starter": *"[^"]*"' $K/code/config_N1_02.json; echo "starter of the Wayformer subset alive now: $(pgrep -f 'start60\\.py' | tr '\\n' ' ')"
echo '{{"window_s": 1.5, "check_s": 1, "speed": {{"1": 1.0, "2": 1.6, "3": 1.5}}}}' > $K/standin.json
for s in 20261006 20261007 20261008; do echo $s > $K/s0/formal_s0_$s.npz; echo "{{\\"seed\\": $s, \\"windows\\": 5858, \\"npz_sha256\\": \\"$(sha256sum < $K/s0/formal_s0_$s.npz | cut -d' ' -f1)\\"}}" > $K/s0/formal_s0_$s.json; done
(cd $K; sha256sum code/*.py shards/* > SUMS); D=$(sha256sum < $K/SUMS | cut -d' ' -f1); E=$(sha256sum < $K/code/config_N1_02.json | cut -d' ' -f1); cp $J/trial/trial.log $J/trial/card_two.json $K/trial/
{"".join(parts)}for f in $T/*.sh; do sed -i "s/@S@/$D/; s/@C@/$E/" $f; done
set +e; r() {{ echo "== $1 ($2)"; bash $T/$1.sh; echo "EXIT $?"; }}; alive() {{ tmux has-session -t "=cl1180_reh" 2>/dev/null && echo SESSION_THERE || echo NO_SESSION; }}
cp $K/code/config_N1_02.json $T/config_good; echo ' ' >> $K/code/config_N1_02.json; r arm243_n1_02 "configuration changed by one space: must refuse"; alive; cp $T/config_good $K/code/config_N1_02.json
sed 's/"over_1e3_rows": 0/"over_1e3_rows": 1/' $J/trial/card_two.json > $K/trial/card_two.json; cmp -s $J/trial/card_two.json $K/trial/card_two.json && echo NOT_CHANGED; r arm243_n1_02 "one row over 1e-3 m in the trial reading: must refuse"; alive; cp $J/trial/card_two.json $K/trial/card_two.json
r arm243_n1_02 "must start"; alive; r progress243_n1_01 "must print"; r yield243_n1_01 "must end the job"; for i in $(seq 60); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; sleep 1; tail -1 $K/job_N1.log
echo ' ' >> $K/code/config_N1_02.json; r again243_n1_02 "configuration changed: must refuse"; alive; cp $T/config_good $K/code/config_N1_02.json; r again243_n1_02 "must go on"; for i in $(seq 100); do tail -1 $K/job_N1.log | grep -q ' JOB_END ' && break; sleep 1; done; tail -1 $K/job_N1.log; echo "done $(ls $K/done | wc -l) of 12 starts $(grep -c ' SHARD_START ' $K/job_N1.log)"; tmux ls
'''
(H / 'scripts/rehearse243_02.sh').open('xb').write(body.encode()); print(hashlib.sha256(body.encode()).hexdigest())
