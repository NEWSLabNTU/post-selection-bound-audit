nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# CL477 start condition 2 (read-only): re-list work/gates; it must hold exactly the 20 files of the plan's section 1
# with unchanged digests, plus 20261007's SEED_MANIFEST / SEED_SEAL / ACCEPT (both PASS).  Prints MATCH or MISMATCH.
T=/home/thsxw/cl131/cl308_womd_noise_w1; G=$T/work/gates; S=$T/work/status
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins
ls -la --time-style=full-iso $G | awk 'NR>3{print $6, $7, $5, $9}'
sha256sum $G/*
ls $S | grep -E "^STOP|^YIELD" || echo "no STOP / YIELD"
ps -o pid,args -u thsxw --no-headers | grep -E "cl308_(cpu|gpu)" | grep -v grep || echo "no cl308 worker"
$P -I - <<'PY'
import hashlib, json, os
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
new7 = ['SEED_MANIFEST_20261007.jsonl', 'SEED_SEAL_20261007.json', 'ACCEPT_20261007.json']
have = sorted(os.listdir(G))
want = sorted(list(exp) + new7)
extra = [x for x in have if x not in want]
missing = [x for x in want if x not in have]
changed = [n for n, h in exp.items() if n in have and hashlib.sha256(open(os.path.join(G, n), 'rb').read()).hexdigest() != h]
ok7 = all(json.load(open(os.path.join(G, n))).get('passed') is True for n in ('SEED_SEAL_20261007.json', 'ACCEPT_20261007.json') if n in have)
print('files', len(have), 'expected', len(want))
print('extra', extra); print('missing', missing); print('changed', changed); print('seed 07 seal/accept passed', ok7)
print('MATCH' if not extra and not missing and not changed and ok7 else 'MISMATCH')
PY
echo === end
