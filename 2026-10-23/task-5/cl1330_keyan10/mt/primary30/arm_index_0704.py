"""Append the 07 formal order receipt to the 05:30 PC inventory only."""
import json
from pathlib import Path
import re
import runpy
from hashlib import sha256


HERE = Path(__file__).resolve().parent
PREVIOUS = 'e448a4cc4e0a4580e2b700c8ea3e495494b661ea587bb1b68b569423cf336748'
START = '1dbb6d30ac49cd9f0c1a12458d48530fed03fd11a25c72a788fe59efd27ba2b4'
CLOSED = 'e4bcfd3f046507f8893ca038dea6c06b3e5a2eb3526c63b55dec387b4cc09b31'
NSS = 'ebe03cc09531c7ebee83d126959aeb4811995011101df869e1a22003f713e51d'
STREAMS = {
    '07': ('44e34286af362163de4936a0e3f110505c7889e342451fd36bea3fbdf9639a0a',
           'f88a2aac2c70f20dba7d9abd96aaca7b7c659edff29a64062f89365a1eaf2763'),
    '08': ('9e77a859a4a088bae43e56449a297f921b3ba4bc2950a65f93fa521e8d2b0da1',
           'beffc2c78a4f798b04c2d83a216d5b2230c7ffce7d1d31a86dde5a36c3332673'),
}


def snapshot():
    path = HERE / 'arm_index_0530.py'
    if sha256(path.read_bytes()).hexdigest() != '187ae15852e24c57a15860c489987b30fea4224e43fb73a9e6f2a43102fd921b':
        raise ValueError('prior verifier')
    old = runpy.run_path(str(path))
    checked, need, sha = old['checked'], old['need'], old['sha']
    raw = checked(old['OUT'] / 'primary30_high_20261222_0530.json', PREVIOUS)
    need(old['snapshot']() == raw)
    obj = json.loads(raw)
    need(obj['release'] is False and obj['read_permit'] is False)
    obj['previous_sha256'] = PREVIOUS
    for seed, (out, status) in STREAMS.items():
        name = 'order139s' + seed + '_collect' + seed + '_handover_0704'
        raw = checked(old['MT'] / 'link08prod' / (name + '.out'), out)
        checker = 'receive_s' + seed
        script = HERE / (checker + '.py')
        checked(script, obj['checks'][checker])
        parsed = runpy.run_path(str(script))['verify']('handover_0704', out, status)
        need(parsed['seed'] == seed and parsed['exit'] == parsed['chain_exit'] == 'None')
        need(parsed['scientific_release'] is False and parsed['pair'] is None)
        need(set(parsed['arms']) == {'formal'})
        obj['observations'][name] = dict(stdout=out, status=status)
        row = obj['seeds']['202610' + seed]
        need(row['O_CERT'] is None and row['pair'] is None and row['release'] is False)
        if seed == '08':
            need(old['arm08'](raw, parsed) == row['O'])
            continue
        need(row['O'] is None and row['original_C_exit'] == 1 and row['original_C_end'] == 'UNKNOWN')
        arm = parsed['arms']['formal']
        need(arm['start'] == START and arm['closed'] == CLOSED)
        need(arm['H'] == 'pass' and arm['order'] == 148468)
        need(parsed['nss'] == {'formal': ('mapped_validated', NSS)})
        line, = (v for v in raw.splitlines(keepends=True) if v.startswith(b'formal CLOSED '))
        _, _, digest, payload = line.split(b' ', 3)
        need(sha(payload) == digest.decode() == CLOSED)
        rec = json.loads(payload)
        need(rec['role'] == 'formal' and rec['start'] == START and rec['nss'] == NSS)
        need(rec['release'] is False and rec['totals']['windows'] == 5858)
        need(rec['totals']['actions'] == arm['order'] and rec['totals']['actions_equal_to_the_native_input'] == 5858)
        need([(s['phase'], s['rc']) for s in rec['stages']] == [('produce', 0), ('verify', 0)])
        need(rec['stages'][0]['end'] <= rec['stages'][1]['start'])
        need(set(rec['pins']) == {'RUN_IDENTITY.json', 'HEADER.json', 'LEDGER.jsonl', 'READBACK.json'})
        for value in [rec['host'], rec['manifest'], rec['verification'], *rec['pins'].values()]:
            need(re.fullmatch('[0-9a-f]{64}', value))
        row.update(receipt=out, nss=parsed['nss'],
                   O=dict(closed=CLOSED, host_check=rec['host'], manifest=rec['manifest'],
                          verification=rec['verification'], pins=rec['pins']))
    return runpy.run_path(str(HERE / 'high_order_index.py'))['wire'](obj)


if __name__ == '__main__':
    data = snapshot()
    output = HERE.parents[1] / 'records/primary30_high_20261222_0704.json'
    if not output.exists():
        with output.open('xb') as fh:
            if fh.write(data) != len(data):
                raise IOError('index write')
    if output.read_bytes() != data:
        raise ValueError('different inventory')
    print(output.name, sha256(data).hexdigest())
