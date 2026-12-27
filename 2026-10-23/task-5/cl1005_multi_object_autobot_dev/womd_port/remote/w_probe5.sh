set -u
W=/mnt/evo/thsxw/womd_eval/formal_v1
sha256sum $W/phase_b_r3/B0_READY.json $W/phase_b_s3/B0_READY.json $W/CONFIG_DIFF_CL250.json $W/phase_b_s3/CONFIG_BIND_20261008.json $W/cache/WINDOWS.jsonl
python3 - <<'PY'
import json
W='/mnt/evo/thsxw/womd_eval/formal_v1'
for p in ('/phase_b_r3/B0_READY.json','/phase_b_s3/B0_READY.json'):
    d=json.load(open(W+p)); print(p, sorted(d), {k:(v['path'],v['sha256'][:8]) for k,v in d['checkpoints'].items()}, 'yaml_shas' in d)
for p in ('/CONFIG_DIFF_CL250.json','/phase_b_s3/CONFIG_BIND_20261008.json'):
    d=json.load(open(W+p)); b=d['binds']; print(p, sorted(d)[:12], {k:(v['path'], v['sha256'][:8], len(v['bound_source_sha256']), len(v['bound_import_sha256'])) for k,v in b.items()})
F='/home/thsxw/cl436_womd_reader/formal_dev35_evo20'
import os
for root in (F+'/run-root', '/mnt/evo/thsxw/cl436_a_dev35_02/run'):
    r=json.load(open(root+'/shared/INDEX_RECEIPT.json')); print(root, r)
    for s in (20261006,20261007,20261008):
        a=json.load(open('%s/seed/%d/SEED_AGGREGATES.json'%(root,s)))
        print(s, 'item12 12a swap|donor', {k:a['item12']['12a']['swap|donor'].get(k) for k in ('point','A95','numerator_support','denominator_support','empty_pool')})
        p=json.load(open('%s/seed/%d/PROJECTION_SIGN.json'%(root,s))); print('   donor_sequence', p.get('donor_sequence'))
PY
python3 -c "import json;d=json.load(open('/mnt/evo/thsxw/cl436_a_dev35_02/run/joint/THRESHOLDS.json'));print({k:d[k] for k in ('delta_W_mm','gates','n')})"
sha256sum /mnt/evo/thsxw/cl436_a_dev35_02/run/joint/THRESHOLDS.json /mnt/evo/thsxw/cl436_a_dev35_02/run/shared/INDEX_RECEIPT.json
for s in 20261006 20261007 20261008; do sha256sum /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/$s/PROJECTION_SIGN.json /mnt/evo/thsxw/cl436_a_dev35_02/run/seed/$s/PROJECTION_SIGN.json; done
diff -rq /home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35 /mnt/evo/thsxw/cl436_a_dev35_02/deploy/dev35 && echo "dev35 trees identical"
ls -la /home/thsxw/cl131/formal_s20261008/code/cl131 | head -20; sha256sum /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162/core.py
ionice -p $$; cat /proc/swaps
echo === end
