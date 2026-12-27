set -u
date -Iseconds
ls -d /mnt/evo/thsxw/cl436_a_dev35* 2>&1
for T in /mnt/evo/thsxw/cl436_a_dev35_02 /mnt/evo/thsxw/cl436_a_dev35; do
  [ -d $T ] || continue
  echo "== $T"; ls -la $T | head -30
  ls -la $T/run 2>/dev/null | head; ls -la $T/run/joint 2>/dev/null | head -14; ls -la $T/run/shared 2>/dev/null
  for s in 20261006 20261007 20261008; do ls -la $T/run/seed/$s 2>/dev/null | grep -E 'ARM_GAINS|SEED_AGG|FINAL_IDS|MAPPING' ; sha256sum $T/run/seed/$s/ARM_GAINS.csv $T/run/seed/$s/SEED_AGGREGATES.json $T/run/seed/$s/FINAL_IDS.json 2>/dev/null; done
  find $T/stage -maxdepth 3 -name '*.npz' -exec ls -la {} \; 2>/dev/null; sha256sum $T/stage/adapter/ADAPTER.npz 2>/dev/null
  find $T -maxdepth 3 \( -name '*CONFIG*.json' -o -name '*config*.json' -o -name 'A_RELEASE.json' \) 2>/dev/null | head -10
done
F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
echo "== formal"; ls -la $F; ls -la $F/run-root/shared; ls $F/deploy; sha256sum $F/run-root/joint/THRESHOLDS.json $F/run-root/shared/INDEX_RECEIPT.json
python3 - <<'PY'
import json
F='/home/thsxw/cl436_womd_reader/formal_dev35_evo20'
print('THRESHOLDS', json.load(open(F+'/run-root/joint/THRESHOLDS.json')))
r=json.load(open(F+'/run-root/joint/READINGS.json'))
print('census', {k: r['census'].get(k) for k in ('n_passing','passing','gates')})
print('W2', {k: r['endpoints']['W2'].get(k) for k in ('point','A95','state','AF','AF_state')})
for s in ('20261006','20261007','20261008'):
    a=json.load(open(F+'/run-root/seed/%s/SEED_AGGREGATES.json'%s))
    pf=a['arms']['per_fold']['S|F0']
    print(s, 'n', a['n'], 'S per_fold', [(x['outer_fold'], x['chosen'].get('alpha'), x['chosen'].get('lam'), x['chosen'].get('tau')) for x in pf])
    print(s, 'acted S', a['arms']['acted_counts'].get('S|F0'), 'replaceable', a['arms']['replaceable'])
PY
echo === end
