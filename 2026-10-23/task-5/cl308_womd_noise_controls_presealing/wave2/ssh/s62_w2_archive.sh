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
for line in """3723f7f27f3721b7dfb655f2cacdb4ae037806cb2d8e4e48044069da7d332682  ACCEPT_20261006.json
4da65dcd043aed70c9ec25833b75127c058dc5a4e5aa6d3116c83146387a6a30  CODE_PIN.json
44d9ee2ddad59aea27d7511bac5bf13a3bd8190b183f8f3530bd74d414dd0048  DENIAL_TEST.json
e72a4b205066a95b044558896bd3896467f8abe3cbce7280b3057d1f4da4519e  GATE_K.json
1756636cd3ec506af6a83e27d8c62613b81b484781ea9c254957ca80ab3c74c3  GATE_P.json
b8aec9547000e72bcaf37c7e3bc86fe240be4c897bfabfaf7b9a24ff913d1659  GATE_PSEUDOTRUTH.json
284c31d299024dd4f66aae70124673d10c17e7437d59a474255522000f21893b  GATE_ROSTER.json
ef62b5069c2cea759eb5796aa505025d748a67bb627206bbf1a674742fd774e1  GATE_R_20261006.json
9128af7907a66a906b1242f37a5c7d9308d2047cfd9b44043ecdbe090d0fb8be  GATE_R_20261007.json
166b758b2f358db19c37c9049298551f3d9cd81e988227d6b6c0a211e4588623  GATE_T.json
0d2361457eedee52d757ce74baf70b22a8dd0d9cf563ba99802d4a0bf300207b  GATE_U.json
e7e710f0d9b55e9ae8e29eb0fc34165cf599f92c61d5874296ca06d478fe3b11  GATE_V_20261006.json
118c61a3bf8a47e0acc25062c6a435e376a95fb15807885ac5ae506975b0f537  GATE_V_20261007.json
6dc2126f381c172260e6fb06c16e65d8d0cb97d33aad3693540dcb248bdb7b1b  GUARD_CHANGE_RECORD.json
844bae602b8460739c72a05308284c06734e75b20baadac2572ddcd060e850b7  IDENTITY_MAP.jsonl
e42277d414bdad5f22ddefb99653ea752590b45939157eaf2f06ff2baae7ca6f  INSPECT_ROSTER.json
48dff7403e9a3895604281c71503143367da27a8372b10679c1b86653a67e7d8  SEED_MANIFEST_20261006.jsonl
7d791fd8919039bde1728613bf69f70fb9d87d47195900a66a7504e5b5686c8f  SEED_SEAL_20261006.json
f087e25dffaaaad3f718af9aa8b0f529e38c077ee0f85f947e54b6816e0b825d  V_20261006.jsonl
df414dd389923ed787186841b4fc6116d4de7c34230039f06eb13fb5e52ced11  V_20261007.jsonl""".strip().splitlines():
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
