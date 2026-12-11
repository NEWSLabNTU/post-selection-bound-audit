PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /home/thsxw/cl436_womd_reader/tmp && nice -n 19 ionice -c2 -n7 $PY -I - <<'EOF'
import json, hashlib
G = '/home/thsxw/cl131/cl308_womd_noise_w1/work/gates'
gc = json.load(open(G + '/GUARD_CHANGE_RECORD.json', encoding='utf-8'))
print('sha', hashlib.sha256(open(G + '/GUARD_CHANGE_RECORD.json', 'rb').read()).hexdigest())
print('files', json.dumps(gc['files'], indent=1))
for c in gc['changes']:
    print('change', json.dumps({k: (v[:160] if isinstance(v, str) else v) for k, v in c.items() if k != 'diff'}))
print('reuse_basis', gc['reuse_basis'][:600])
print('reused_receipts', json.dumps(gc['reused_receipts'], indent=1)[:1500])
print('reuse_checks keys', {k: (sorted(v.keys()) if isinstance(v, dict) else v) for k, v in gc['reuse_checks'].items()})
print('reuse_checks logs', json.dumps(gc['reuse_checks'].get('logs'), indent=1)[:1500])
print('section3', json.dumps(gc.get('section3_further_changes'))[:800])
print('fdeploy changed', gc['function_digests_vs_deploy_s03']['changed'])
print('module change', gc['module_level_change_outside_install_guards'][:300])
print('written', gc.get('written'), 'record', gc.get('record'))
EOF
