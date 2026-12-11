nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
# CL167 supplement 01: deploy, then (CPU only, nice 19) cl152 unit tests, wrapper test 2 (synthetic), wrapper test 1 (seed-2 inputs).
C7=/home/thsxw/cl131/formal_s20261007; D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
W=/home/thsxw/cl131/formal_s20261008/cl167; S151=/home/thsxw/cl131/cl151_scoring; S152=/home/thsxw/cl131/cl152_desc
REG=/home/thsxw/cl131/formal_s20261008/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $W && { echo "STOP: $W exists"; exit 3; }
mkdir -p $W && cd $W && echo '__B64__' | base64 -d > deploy_cl167.tar && tar -xf deploy_cl167.tar < /dev/null
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl167.tar __TARSHA__
chk cl152_desc.py 072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59
chk tests/test_cl152_desc.py 79d0bdb81b1bcbe84aeb5d798ee70ebcc442ddcd1fd52dc7182a729a2477b898
chk stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
chk inputs/development_v2_full_recordings.csv 8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df
chk inputs/a3_783.csv b40aafc4dd72ec5abfb251dd8af8aeb876dc87c73397596c396a940b2691070d
chk cl100_f3_scorer/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
chk cl100_f3_scorer/reference_predictors.py c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
chk cl167_wrap.py __WRAPSHA__
chk test2_synth.py __T2SHA__
echo "== test-1 inputs (seed 2, as CL152)"
chk $C7/ledger/HEADER.json 26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e
chk $C7/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $S151/out/windows.csv 01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe
chk $S151/out/SUMMARY.json 2b388be6e84d961c38f7e260d25c67c8d362ccb0141ccb1a2206f3132b9130f2
chk $REG 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
HG=$(nice -n 19 sha256sum $D/h5_b1/0.h5 | cut -c1-64); echo "$HG  $D/h5_b1/0.h5"; [ "$HG" = ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa ] || { echo "STOP: SHA mismatch H5"; exit 4; }
T=$(env PYTHONPATH=$C7/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$T"
[ "$T" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
cat > $W/unlock_scoring.json <<J
{"purpose": "scoring", "registration_sha256": "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd", "phrase": "DEV-UNBLIND:scoring:9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd", "registration_path": "$REG"}
J
cat $W/unlock_scoring.json; sha256sum $W/unlock_scoring.json
cat > $W/t1_compare.py <<'PY'
import hashlib, json, os, sys
new, old = sys.argv[1], sys.argv[2]          # new: test-1 dir, old: CL152 dir on 241
def h(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
files = ['T1_B1.csv', 'T2_B2.csv', 'T3_B4.csv', 'T4_B5.csv', 'T5_B9.csv', 'BANDS.json', 'window_quantities.csv', 'RUN_CHECKS.json']
res = {'files': {}}
for f in files:
    a, b = os.path.join(new, 'out', f), os.path.join(old, 'out', f)
    res['files'][f] = {'new': h(a) if os.path.exists(a) else None, 'cl152': h(b), 'identical': os.path.exists(a) and h(a) == h(b)}
a, b = os.path.join(new, 'PREFLIGHT.json'), os.path.join(old, 'PREFLIGHT.json')
res['files']['PREFLIGHT.json'] = {'new': h(a), 'cl152': h(b), 'identical': h(a) == h(b)}
# RUN_CHECKS.json: list every differing key path (values are not printed)
def paths(o, p=''):
    if isinstance(o, dict):
        out = {}
        for k, v in o.items(): out.update(paths(v, p + '/' + k))
        return out
    return {p: o}
if os.path.exists(os.path.join(new, 'out', 'RUN_CHECKS.json')):
    x = paths(json.load(open(os.path.join(new, 'out', 'RUN_CHECKS.json'))))
    y = paths(json.load(open(os.path.join(old, 'out', 'RUN_CHECKS.json'))))
    res['run_checks_differing_keys'] = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
print(json.dumps(res, indent=1, sort_keys=True))
PY
mkdir -p $W/tmp $W/t1/out
cat > $W/run.sh <<RUN
cd $W
export CUDA_VISIBLE_DEVICES= PYTHONPATH=$C7/code TMPDIR=$W/tmp
nice -n 19 env CL152_TOOLS=$C7/code CL152_SCORER=$W/cl100_f3_scorer CL152_STAT_INFERENCE=$W/stat_inference.py $PY -B -W ignore -m unittest -v tests.test_cl152_desc < /dev/null > $W/tests.log 2>&1
echo "cl152_tests_rc=\$?" > $W/stage.rc
nice -n 19 $PY -B $W/test2_synth.py --wrap $W/cl167_wrap.py --cl152 $W/cl152_desc.py --scorer-dir $W/cl100_f3_scorer --stat-inference $W/stat_inference.py --city-csv $W/inputs/development_v2_full_recordings.csv --list783 $W/inputs/a3_783.csv --tmp $W/t2 < /dev/null > $W/t2.json 2> $W/t2.stderr
echo "test2_rc=\$?" >> $W/stage.rc
grep -q "^cl152_tests_rc=0$" $W/stage.rc && grep -q "^test2_rc=0$" $W/stage.rc || exit 0
nice -n 19 $PY -B $W/cl167_wrap.py --cl152 $W/cl152_desc.py preflight --ledger $C7/ledger --cache $C7/cache_v2 --windows $S151/out/windows.csv --city-csv $W/inputs/development_v2_full_recordings.csv --list783 $W/inputs/a3_783.csv --stat-inference $W/stat_inference.py < /dev/null > $W/t1/PREFLIGHT.json 2> $W/t1/preflight.stderr
echo "test1_preflight_rc=\$?" >> $W/stage.rc
/usr/bin/time -v -o $W/t1/run.time nice -n 19 $PY -B $W/cl167_wrap.py --cl152 $W/cl152_desc.py run --ledger $C7/ledger --cache $C7/cache_v2 --windows $S151/out/windows.csv --actions $S151/out/actions.csv --city-csv $W/inputs/development_v2_full_recordings.csv --list783 $W/inputs/a3_783.csv --stat-inference $W/stat_inference.py --h5 $D/h5_b1/0.h5 --scorer-dir $W/cl100_f3_scorer --dev-unlock-json $W/unlock_scoring.json --out $W/t1/out < /dev/null > $W/t1/run.stdout 2> $W/t1/run.stderr
echo "test1_run_rc=\$?" >> $W/stage.rc
nice -n 19 $PY -I -B $W/t1_compare.py $W/t1 $S152 > $W/t1_compare.json 2> $W/t1_compare.stderr
echo "test1_compare_rc=\$?" >> $W/stage.rc
RUN
cat $W/run.sh; sha256sum $W/run.sh $W/t1_compare.py
nohup setsid sh $W/run.sh < /dev/null > $W/run_wrapper.log 2>&1 &
echo $! > $W/run.pid
sleep 5; ps -o pid,lstart,stat,args --ppid $(cat $W/run.pid) | cut -c1-150
date -Iseconds
echo === end
