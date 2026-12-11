"""Local comparisons and single-field controls. No server connection."""
import argparse
import base64
import copy
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parents[2]
MANIFEST = WORKSPACE / 'cl654_cl649_report_gate/UPSTREAM_dea7c744_MTR_FILE_DIGESTS.sha256'
T1 = WORKSPACE / 'cl471_wayformer_training/raw/t1_imports.txt'
BASE = 'unitraj/datasets/base_dataset.py'
A1_FIXTURE = 'unitraj/models/mtr/transformer/position_encoding_utils.py'
PHYSICAL_CARDS = 2

def load_manifest():
    rows = {}
    for line in MANIFEST.read_text(encoding='utf-8').splitlines():
        digest, path = line.split('  ', 1)
        assert re.fullmatch(r'[a-f0-9]{64}', digest)
        assert re.fullmatch(r'[A-Za-z0-9_./-]+', path) and not path.startswith('/')
        assert '..' not in path.split('/') and path not in rows
        rows[path] = digest
    assert len(rows) == 39 and BASE in rows
    return rows

def load_baseline():
    row = next(line for line in T1.read_text(encoding='utf-8').splitlines()
               if line.startswith('route '))
    # The recorded output is clipped after the complete base_dataset object.
    key = '"unitraj.datasets.base_dataset": '
    row, _ = json.JSONDecoder().raw_decode(row.split(key, 1)[1])
    assert row['file'] == BASE and re.fullmatch(r'[a-f0-9]{64}', row['sha256'])
    return row['sha256']

def read_records(path):
    rec = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        kind, value = line.split(' ', 1)
        rec.setdefault(kind, []).append(json.loads(value))
    return rec

def digest_report(case, path, observed, expected):
    result = 'MATCH' if observed == expected else 'DIFFERENT'
    print(f'{case} {path} observed={observed} expected={expected} {result}')
    return observed == expected

def card_check(case, snapshot):
    cards = snapshot['gpus']
    count = len(cards)
    print(f'{case} physical_cards observed={count} expected={PHYSICAL_CARDS}')
    assert len({gpu['id'] for gpu in cards}) == count
    return count == PHYSICAL_CARDS

def build(output):
    template = (HERE / 'probe_template.sh').read_text(encoding='utf-8')
    assert template.count('@MANIFEST_PATHS@') == 1
    source = template.replace('@MANIFEST_PATHS@', '\n'.join(load_manifest()))
    with output.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(source)

def compare(raw):
    rec = read_records(raw)
    baseline = load_baseline()
    manifest = load_manifest()
    route = rec['RESOLUTION'][0]
    assert route['root_exists'] and not route['target_imported']
    assert route['unitraj']['locations'] == [route['root'] + '/unitraj']
    rows = rec['SHA']
    assert [r['path'] for r in rows] == list(manifest)
    actual = {r['path']: r['sha256'] for r in rows}
    matches = sum(digest_report('A1', p, actual[p], want) for p, want in manifest.items())
    print(f'A1 matches={matches} differences={len(manifest)-matches}')
    digest_report('A2', BASE, actual[BASE], baseline)
    gpu = rec['GPU'][0]
    assert card_check('A4', gpu)
    assert int(gpu['reported_attached_gpus']) == PHYSICAL_CARDS
    for card in gpu['gpus']:
        assert card['model'] and card['total'] and card['used'] and card['processes_xml_present']
        print('A4', gpu['time'], card['model'], card['total'], card['used'],
              f'own_compute_or_graphics_processes={len(card["own_pids"])}', card['id'])

def test_digests(raw, scratch):
    rec = read_records(raw)
    recorded = {r['path']: r['sha256'] for r in rec['SHA']}
    contents = {r['path']: base64.b64decode(r['bytes_b64'], validate=True)
                for r in rec['FIXTURE']}
    for case, path, baseline in [('A1', A1_FIXTURE, load_manifest()[A1_FIXTURE]),
                                 ('A2', BASE, load_baseline())]:
        original = contents[path]
        assert original
        changed = bytes([original[0] ^ 1]) + original[1:]
        fixture = scratch / (case + '_' + Path(path).name)
        replacement = fixture.with_name(fixture.name + '.one_byte_changed')
        with fixture.open('xb') as handle:
            handle.write(original)
        with replacement.open('xb') as handle:
            handle.write(changed)
        assert sum(x != y for x, y in zip(original, changed)) == 1
        observed = hashlib.sha256(fixture.read_bytes()).hexdigest()
        rejected = hashlib.sha256(replacement.read_bytes()).hexdigest()
        expected = recorded[path]
        print(f'{case} fixture governed_reference={baseline} saved_server_hash={expected}')
        assert digest_report(f'{case} control', fixture.name, observed, expected)
        assert not digest_report(f'{case} one-byte counterexample', replacement.name, rejected, expected)

def test_cards(raw, negative):
    snapshot = read_records(raw)['GPU'][0]
    assert card_check('A4 stored output control', snapshot)
    changed = copy.deepcopy(snapshot)
    del changed['gpus'][-1]
    with negative.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write('GPU ' + json.dumps(changed, ensure_ascii=True) + '\n')
    assert not card_check('A4 stored output with one card removed', read_records(negative)['GPU'][0])

def quote_report(observed, want):
    print('A3', want['file'], want['line'], 'observed=', repr(observed),
          'expected=', repr(want['text']), 'MATCH' if observed == want['text'] else 'DIFFERENT')
    return observed == want['text']

def quotes(raw, proposed):
    rec = read_records(raw)
    sources = {r['file']: r['lines'] for r in rec['SOURCE']}
    cases = json.loads(proposed.read_text(encoding='utf-8'))
    assert cases
    for want in cases:
        observed = sources[want['file']][want['line'] - 1]
        assert quote_report(observed, want)
    changed = dict(cases[0])
    changed['text'] += '!'
    observed = sources[changed['file']][changed['line'] - 1]
    assert not quote_report(observed, changed)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['build', 'digests', 'compare', 'cards', 'quotes'])
    parser.add_argument('input', type=Path)
    parser.add_argument('second', type=Path, nargs='?')
    a = parser.parse_args()
    if a.mode == 'build':
        build(a.input)
    elif a.mode == 'digests':
        test_digests(a.input, a.second)
    elif a.mode == 'compare':
        compare(a.input)
    elif a.mode == 'cards':
        test_cards(a.input, a.second)
    elif a.mode == 'quotes':
        quotes(a.input, a.second)
