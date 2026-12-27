# read-only: seed 07's finished chain: seals, their top files read again, file counts, header facts beside seed 06's, free space, who holds the card
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
date '+NOW %F %T %z'
tmux ls -F '#{session_name}' | grep '^wfp7_\|^wfobs_' | tr '\n' ' '; echo
nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import hashlib, json, os
from pathlib import Path
W = Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020')
sha = lambda b: hashlib.sha256(b).hexdigest()
doc = json.loads((W / 'RELEASE/RELEASE_P7_S07_LATER.json').read_bytes())
rows = [json.loads(x) for x in (W / 'waiter_s07_later/events.jsonl').read_text().splitlines()]
ends = {r['n']: r for r in rows if r['kind'] == 'segment_end'}
print('CHAIN', len(doc['segments']), 'segments, ended', len(ends), 'rc', sorted({r['rc'] for r in ends.values()}), 'sealed', sorted({r['sealed'] for r in ends.values()}), json.loads((W / 'waiter_s07_later/EXIT.json').read_bytes()))
print('REARM', json.loads((W / 's07_rearm_chain/EXIT.json').read_bytes()), 'kinds', sorted({json.loads(x)['kind'] for x in (W / 's07_rearm_chain/events.jsonl').read_text().splitlines()}))
facts = {}
for n, p in enumerate(doc['segments']):
    for seed in ('07', '06'):
        d = Path(p['output'].replace('/s07_', '/s%s_' % seed))
        raw = (d / 'SEAL.json').read_bytes()
        seal, head = json.loads(raw), json.loads((d / 'HEADER.json').read_bytes())
        bad = [k for k, r in seal['files'].items() if sha((d / k).read_bytes()) != r['sha256']]
        listed = len((d / 'FILES.sha256').read_text().splitlines())
        count = sum(len(f) for _, _, f in os.walk(str(d)))
        b = head['binding']
        size = sum(os.stat(os.path.join(a, x)).st_blocks * 512 for a, _, f in os.walk(str(d)) for x in f)
        good = not bad and seal['status'] == 'sealed' and listed == seal['listed_files'] == count - 2 and (d / 'SEAL.json').stat().st_mode & 0o777 == 0o444 and not (d / 'FAILED.json').exists()
        facts[seed, n] = (head['windows'] if 'windows' in head else head['R'].get('windows'), head.get('windows_with_rows'), head.get('rows'), head['code_sha256'], b['cache_sha256'], b['input_window_set_sha256'])
        if seed == '07':
            print('SEG', n, d.name, 'SEAL_OK' if good else 'SEAL_BAD %s' % bad, sha(raw), 'bound_seed', b['seed'], 'windows', facts[seed, n][0], 'with_rows', facts[seed, n][1], 'rows', facts[seed, n][2], 'amplitude', head.get('set', {}).get('amplitude_m'), 'files', count, 'bytes', size, 'wall', ends[n]['wall_seconds'], 'peak', head.get('peak_reserved_bytes'))
    print('  SAME_AS_06', facts['07', n] == facts['06', n])
z = json.loads((W / 'sets/s07_zero_gates/HEADER.json').read_bytes())
print('ZERO', json.dumps({k: z[k] for k in ('gates', 'R', 'V')}, sort_keys=True)[:1800])
zs = sha((W / 'sets/s07_zero_gates/SEAL.json').read_bytes())
print('ZERO_SEAL_USED_BY_ALL', all(r['filled'] == {'zero_gates_seal_sha256': zs} for r in rows if r['kind'] == 'segment_start' and r['n']))
print('FAILED_FILES', [str(x) for x in (W / 'sets').glob('*/FAILED.json')], 'MOVED', [x.name for x in list(W.glob('*.failed_*')) + list((W / 'sets').glob('*.failed_*'))])
s = os.statvfs(str(W)); print('FREE', s.f_bavail * s.f_frsize)
print('READ_OK')
PY
echo "RC $?"
