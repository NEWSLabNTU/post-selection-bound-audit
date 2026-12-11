N=/home/thsxw/cl131/cl449_blindfit; R=$N/rehearsal_v3
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat $R/queue.log; ls $R; cat $R/queue.done 2>/dev/null
env -i PATH=/usr/bin:/bin $PY -I -B - "$R" <<'EOF'
import hashlib, json, os, stat, sys
R = sys.argv[1]
out = {}
for s in (20261006, 20261007, 20261008):
    rec = {}
    for k in (1, 2):
        p = os.path.join(R, 'run_s%d_R%d' % (s, k), 'public', 'R%d-s%d' % (k, s), 'RECEIPT.json')
        if os.path.exists(p):
            rec[k] = open(p, 'rb').read()
    if len(rec) < 2:
        out[s] = {'complete': False}
        print(s, 'incomplete'); continue
    a, b = json.loads(rec[1]), json.loads(rec[2])
    diff = sorted(k for k in a if a[k] != b[k])
    sha = {}
    for k in (1, 2):
        sd = os.path.join(R, 'run_s%d_R%d' % (s, k), 'sealed', 's%d' % s)
        os.chmod(sd, 0o500)
        hp = os.path.join(sd, 'HANDOFF.bin')
        os.chmod(hp, 0o400)
        data = open(hp, 'rb').read()
        sha[k] = (hashlib.sha256(data).hexdigest(), len(data))
        os.chmod(hp, 0); os.chmod(sd, 0)
    out[s] = {'complete': True, 'receipt_fields_differing': diff, 'R1': a, 'R2': b,
              'handoff_sha256_len': [sha[1], sha[2]], 'handoff_bytes_identical': sha[1] == sha[2],
              'receipt_handoff_matches_file': a['handoff_sha256'] == sha[1][0] and b['handoff_sha256'] == sha[2][0]}
    print(s, 'differing receipt fields:', diff, '| handoff identical:', sha[1] == sha[2], sha[1][0], sha[1][1])
json.dump(out, open(os.path.join(R, 'REHEARSAL_COMPARE.json'), 'w'), indent=1, sort_keys=True)
EOF
for f in $R/run_s*/public/*/RECEIPT.json; do echo "== $f $(stat -c %y $f)"; cat $f; done
