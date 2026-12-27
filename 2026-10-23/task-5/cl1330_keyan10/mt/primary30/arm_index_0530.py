"""PC-only snapshot of accepted highest-precision order arms on Dec 22.

The two-arm verifier remains mandatory for a pair. A single arm in this
inventory is never an authorization, a pair, or a scientific release.
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import runpy


HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'records'
MT = HERE.parents[2] / 'cl829_mtr_formal_training_entry/exec/cl1330_mt'
OLD = '0ce8f9c054010a1bd930ce7c625985f1c409ac127b57dae03251544241fae0ec'
CLOSED = 'fdac890182183c41c7342aedf2e8e90e93d8fc0e160df12191bd435855ef003e'
START = '7e9b516a93b60dfe15ff698df79b7d0ca9fcb026e9bbe3f10ff7743c0048c310'
STREAMS = {
    '08_0358': ('84772d5bd38f0be7e367a8ed0ce12701a84da86d26d2a34b08e8f28e8a773e5a',
                '5d77003dc59c49369c39878cb1105482b6463060f3fb16f1e2c5946f2588109a'),
    '08_0530': ('917cdc460bf3688bbc17650a8f99b33cc5501bb897402d93f6a982b265839f90',
                '136010b9fc113503426b4c568d9a01d97138fd7fa5e7bac61055839006f750e7'),
    '07_0530': ('926984027f67227d5c1ef882f351c21bd7b73d32aa24be33ebde35d5de495eec',
                'd4e888d615477048bf91bf076623aa76a3a5aad9b1fc905570cd4db614ccba45'),
}
TOOLS = {
    'high_order_index': '544b4d786b0fe66f6effa829f27d58c6f4210c8e164442b0688da0a0ab3e7628',
    'receive_s07': '36d6ed28a078af9ffd5d7113cfcda27e80e57705a9aad51d641b4f9375cdc06e',
    'receive_s08': 'f147d5e56bae562e0787395dd2af354f1552d6372a20568fa84813be32ad2941',
}


def need(ok):
    if not ok:
        raise ValueError('order snapshot mismatch')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(path, pin):
    data = path.read_bytes()
    need(sha(data) == pin)
    return data


def arm08(stream, accepted):
    need(accepted['seed'] == '08' and set(accepted['arms']) == {'formal'})
    need(accepted['pair'] is None and accepted['scientific_release'] is False)
    summary = accepted['arms']['formal']
    need(summary['start'] == START and summary['closed'] == CLOSED)
    need(summary['H'] == 'pass' and summary['order'] == 148468)
    line, = (line for line in stream.splitlines(keepends=True) if line.startswith(b'formal CLOSED '))
    _, _, pin, raw = line.split(b' ', 3)
    need(sha(raw) == pin.decode() == CLOSED)
    obj = json.loads(raw)
    need(obj['start'] == START and obj['role'] == 'formal' and obj['release'] is False)
    need([s['phase'] for s in obj['stages']] == ['produce', 'verify'])
    need([s['rc'] for s in obj['stages']] == [0, 0])
    need(obj['stages'][0]['end'] <= obj['stages'][1]['start'])
    need(set(obj['pins']) == {'RUN_IDENTITY.json', 'HEADER.json', 'LEDGER.jsonl', 'READBACK.json'})
    for value in [obj['host'], obj['manifest'], obj['verification'], *obj['pins'].values()]:
        need(re.fullmatch('[0-9a-f]{64}', value))
    return dict(closed=CLOSED, host_check=obj['host'], manifest=obj['manifest'],
                verification=obj['verification'], pins=obj['pins'])


def snapshot():
    tools = {}
    for name, pin in TOOLS.items():
        path = HERE / (name + '.py')
        checked(path, pin)
        tools[name] = runpy.run_path(str(path))
    index = tools['high_order_index']
    first = index['received06']()
    need(index['wire'](first) == checked(OUT / 'primary30_high06.json', OLD))
    refs = {}
    arm = None
    for key, (digest, status) in STREAMS.items():
        seed, suffix = key.split('_')
        name = f'order139s{seed}_collect{seed}_handover_{suffix}'
        original = checked(MT / 'link08prod' / (name + '.out'), digest)
        parsed = tools['receive_s' + seed]['verify']('handover_' + suffix, digest, status)
        need(parsed['seed'] == seed and parsed['exit'] == parsed['chain_exit'] == 'None')
        need(parsed['pair'] is None and parsed['scientific_release'] is False)
        if seed == '08':
            current = arm08(original, parsed)
            need(arm is None or current == arm)
            arm = current
        else:
            need(parsed['arms'] == {} and parsed['nss'] == {})
        refs[name] = dict(stdout=digest, status=status)
    need(arm is not None)
    rows = checked(MT / 'order139s08/BINDINGS.tsv', index['BINDINGS']).decode('utf-8-sig')
    models = {r['seed']: r for r in csv.DictReader(rows.splitlines(), delimiter='\t')}
    origins = json.loads(checked(MT / 'receive08/origins.json', index['FEED']))
    seeds = {'20261006': first}
    for seed in ('07','08'):
        file, pin = index['GRANTS'][seed]
        grant = json.loads(checked(HERE / file, pin))
        lines = checked(MT / ('order139s' + seed) / 'FILES', grant['package']).decode().splitlines()
        pins = {n: h for h, n in (line.split('  ') for line in lines)}
        need(pins['BINDINGS.tsv'] == index['BINDINGS'])
        need(pins['highest_order.py'] == 'adaebb598c173997a1c0908be6d862936bd73f9344f7a3056078305973970ad7')
        model = models['202610' + seed]
        need(grant['seed'] == seed and grant['attempt'] == 'ORDER139S' + seed and model['epoch'] == '40')
        seeds[model['seed']] = dict(seed=int(model['seed']), host='139', epoch=40,
            precision='highest', checkpoint=model['checkpoint_sha256'], grant=pin,
            package=grant['package'], feed=index['FEED'], training=origins['c' + seed]['closed'],
            O=arm if seed == '08' else None, O_CERT=None, pair=None, release=False,
            receipt=STREAMS['08_0358'][0] if seed == '08' else None)
    seeds['20261007'].update(original_C_exit=1, original_C_end='UNKNOWN', nss=None)
    return index['wire'](dict(proof_scope='administrative identities of closed arms only',
        seeds=seeds, received06_sha256=OLD, observations=refs, checks=TOOLS,
        precision_equivalence=None, read_permit=False, release=False))


if __name__ == '__main__':
    data = snapshot()
    output = OUT / 'primary30_high_20261222_0530.json'
    if not output.exists():
        with output.open('xb') as fh:
            need(fh.write(data) == len(data))
    need(checked(output, sha(data)) == data)
    print(output.name, sha(data))
