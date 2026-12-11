nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 step 1 (plan section 3.1 steps 2-4): archive wave 1.  Copy work/gates -> work/gates_wave1 (byte copy, per-file
# digest check), copy the three wave-1 seed files -> work/gates_wave1/code_wave1, move the five files the wave-2 stages
# rewrite -> work/gates_wave1_moved (mv, no delete), rename work/ktest -> work/ktest_wave1, write work/ARCHIVE_WAVE1.json,
# make gates_wave1 read-only.  Refuses unless the re-listing matches exactly.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; G=$W/gates; S=$W/status; A=$W/gates_wave1; M=$W/gates_wave1_moved
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
ps -o pid,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)|chain.sh" | grep -v grep && { echo "STOP: a cl308 process is running"; exit 3; }
ls $S | grep -qE "^STOP|^YIELD" && { echo "STOP: STOP / YIELD present"; exit 3; }
[ -e "$A" ] || [ -e "$M" ] || [ -e "$W/ktest_wave1" ] && { echo "STOP: archive target exists"; exit 3; }
$P -I - <<'PY' || exit 3
import hashlib, json, os, sys
G = '/home/thsxw/cl131/cl308_womd_noise_w1/work/gates'
exp = {}
for line in """__EXPECTED__""".strip().splitlines():
    h, n = line.split('  ', 1)
    exp[n] = h
want = sorted(list(exp) + ['SEED_MANIFEST_20261007.jsonl', 'SEED_SEAL_20261007.json', 'ACCEPT_20261007.json'])
have = sorted(os.listdir(G))
bad = have != want or any(hashlib.sha256(open(os.path.join(G, n), 'rb').read()).hexdigest() != h for n, h in exp.items())
bad = bad or not all(json.load(open(os.path.join(G, n))).get('passed') is True for n in ('SEED_SEAL_20261007.json', 'ACCEPT_20261007.json'))
print('re-listing', 'MISMATCH' if bad else 'MATCH')
sys.exit(1 if bad else 0)
PY
mkdir "$A" "$A/code_wave1" "$M"
cp -p $G/* "$A/"
cp -p $T/code/cl308_common.py $T/code/cl308_config.json $T/code/sandbox.sh "$A/code_wave1/"
for f in GATE_ROSTER.json IDENTITY_MAP.jsonl GATE_K.json GATE_PSEUDOTRUTH.json CODE_PIN.json; do mv "$G/$f" "$M/$f"; done
mv "$W/ktest" "$W/ktest_wave1"
$P -I - <<'PY' || exit 3
import hashlib, json, os, time
W = '/home/thsxw/cl131/cl308_womd_noise_w1/work'
h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
A, M, G = W + '/gates_wave1', W + '/gates_wave1_moved', W + '/gates'
rows, ok = [], True
for n in sorted(os.listdir(A)):
    p = os.path.join(A, n)
    if os.path.isdir(p):
        continue
    src = os.path.join(G, n) if os.path.exists(os.path.join(G, n)) else os.path.join(M, n)
    a, s = h(p), h(src)
    rows.append({'file': n, 'archived_sha256': a, 'source': os.path.relpath(src, W), 'source_sha256': s, 'equal': a == s,
                 'bytes': os.path.getsize(p)})
    ok = ok and a == s
code = {f: h(A + '/code_wave1/' + f) for f in ('cl308_common.py', 'cl308_config.json', 'sandbox.sh')}
pinned = {'cl308_common.py': '7704c4ad89f2a63edbba22792ef21d18c709abfce561bd731e9f6d8583947faa',
          'cl308_config.json': 'e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7',
          'sandbox.sh': '83e468adb4dc21057428fcb3cee2f118747cd763aecee78c40bdf2f7fba708d0'}
ok = ok and code == pinned
moved = {n: h(os.path.join(M, n)) for n in sorted(os.listdir(M))}
rec = {'record': 'CL308 wave-1 archive before wave 2 (dispatch CL477 95765d1a...; plan WAVE2_RUN_PLAN.md 0dfcb4ea... section 3.1)',
       'time': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'gates_wave1': rows, 'code_wave1': code, 'code_wave1_equals_wave1_pin': code == pinned,
       'moved_to_gates_wave1_moved': moved, 'ktest_renamed': 'work/ktest -> work/ktest_wave1',
       'remaining_in_gates': sorted(os.listdir(G)), 'all_equal': ok}
fd = os.open(W + '/ARCHIVE_WAVE1.json', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
os.write(fd, (json.dumps(rec, indent=1, sort_keys=True) + '\n').encode()); os.fsync(fd); os.close(fd)
print('archive files', len(rows), 'all_equal', ok, 'code_wave1 == pin', code == pinned)
print('ARCHIVE_WAVE1', h(W + '/ARCHIVE_WAVE1.json'))
import sys; sys.exit(0 if ok else 1)
PY
chmod -R a-w "$A"
echo "$(date -Ins) CL477 step 1: wave-1 gates archived to work/gates_wave1 (read-only), five files moved to work/gates_wave1_moved, ktest -> ktest_wave1" >> $S/stages.log
ls -la "$A" | head -5; ls "$M"; ls $G; du -sb $W/ktest_wave1
date -Ins
echo === end
