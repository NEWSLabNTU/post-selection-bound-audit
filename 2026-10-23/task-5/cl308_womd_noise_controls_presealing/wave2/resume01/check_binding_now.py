"""Before the seal: what it will hash and what the reader will bind (audit N01-N04, C02, F03).  Offline on saved output.

References come from earlier saved records, never from the fresh reading.  Exit 1 on any difference.
The reader's pin rule is receipts.py compare of two waves: equal outside the three seed files and stage.sh.
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R, C = W / 'records', W.parent
T5 = C.parent
F = C / 'wave1' / 'fetched' / 'final' / 'gates'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace').replace('\r', '')


results = []


def check(name, got, want):
    results.append(got == want)
    n = len(want) if isinstance(want, (dict, list)) else 1
    print('%s %s: %d items compared' % ('PASS' if got == want else 'DIFFERENT', name, n))
    if got != want:
        if isinstance(want, dict):
            for k in sorted(set(got) | set(want)):
                if got.get(k) != want.get(k):
                    print('    item', k, 'got', repr(got.get(k)), 'want', repr(want.get(k)))
        else:
            print('    got', repr(got), 'want', repr(want))


p1, p2 = [json.loads(p.read_bytes()) for p in (F / 'CODE_PIN.json', R / 'review_w2a_close' / 'CODE_PIN.json')]
arch = json.loads((R / 'ARCHIVE_WAVE1.json').read_bytes())
out66 = text(T5 / 'cl131_post_seed2_tools' / 'phase_b' / 'ssh_log' / '1415_10.4.42.241' / 'stdout.txt')
old = {'gates_wave1/IDENTITY_MAP.jsonl' if '/gates_wave1/' in p else 'gates/' + p.rsplit('/', 1)[1]: d
       for d, p in re.findall(r'^([0-9a-f]{64})  (\S+)$', out66, re.M)}
want = {'gates/GATE_%s.json' % n: p2['gate_receipts'][n] for n in ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH')}
want['gates/GATE_R_20261008.json'] = sha(R / 'review_r_20261008' / 'GATE_R_20261008.json')
want['gates/GATE_V_20261008.json'] = sha(R / 'review_w2a_close' / 'GATE_V_20261008.json')
want['gates/CODE_PIN.json'] = sha(R / 'review_w2a_close' / 'CODE_PIN.json')
want['gates/IDENTITY_MAP.jsonl'] = old['gates/IDENTITY_MAP.jsonl']
want['DEVIATION_WAVE2.md'] = sha(R / 'DEVIATION_WAVE2.md')
want.update({'gates_wave1/' + x['file']: x['archived_sha256'] for x in arch['gates_wave1']})
want.update({'code_wave1/' + k: v for k, v in arch['code_wave1'].items()})

raw = text(R / 'review_binding_now' / 'RAW.txt')
got = dict(re.findall(r'^D (\S+) (\S+)$', raw, re.M))
check('files on 241 = earlier saved references', got, want)
check('gates_wave1 map = the one the 10:39 roster check compared', want['gates_wave1/IDENTITY_MAP.jsonl'],
      old['gates_wave1/IDENTITY_MAP.jsonl'])
check('10:39 identity-map rule result',
      re.findall(r'identity map: rows (\d+) (\d+) same keys (\w+) rows failing the wave rule (\d+)', out66),
      [('5858', '5858', 'True', '0')])

SEED_FILES = ('cl308_common.py', 'cl308_config.json', 'sandbox.sh')
for key in ('producer_files', 'all_code_sha256'):
    a, b = dict(p1[key]), dict(p2[key])
    check(key + ': same file names', sorted(a), sorted(b))
    differ = sorted(k for k in a if a[k] != b.get(k))
    check(key + ': differing files', differ, sorted(SEED_FILES + (('stage.sh',) if key == 'all_code_sha256' else ())))
for k in ('producer_version', 'tools_sha256', 'schema', 'stream_map', 'batch_size', 'python', 'numpy', 'torch', 'cuda'):
    check('wave pin field ' + k, p2[k], p1[k])
w1cfg = C / 'wave1' / 'code' / 'cl308_config.json'
check('wave-1 config copy = archive', sha(w1cfg), arch['code_wave1']['cl308_config.json'])
check('wave-1 pin config = that file', p1['config'], json.loads(w1cfg.read_bytes()))

dev = text(R / 'DEVIATION_WAVE2.md')
check('deviation record names both common digests in full',
      [p['producer_files']['cl308_common.py'] in dev for p in (p1, p2)], [True, True])

push = T5 / 'cl477_cl308_wave2' / 'PUSH58_DONE.md'
launcher = text(W / 'launcher' / 'built' / 'cl308_w2_launcher.py')
check('PUSH58_DONE digest = launcher constant', sha(push), re.findall(r"^PUSH58_SHA = '([0-9a-f]{64})'", launcher, re.M)[0])
start = json.loads((R / 'review_w2a_close' / 'DECISION.json').read_bytes())['time']
start = datetime.datetime.strptime(start, '%Y-%m-%dT%H:%M:%S.%f%z').timestamp()
check('PUSH58_DONE last modified before START', push.stat().st_mtime < start, True)

print('checks %d, different %d' % (len(results), results.count(False)))
print('%d seed-08 files in gates at the reading (seal outputs not yet expected)'
      % int(re.findall(r'^SEAL_FILES (\d+)$', raw, re.M)[0]))
print('not compared: identity-map rows (their rule was checked at 10:39; the bytes are unchanged if the digest passes);'
      ' compare_common / compare_config / compare_sandbox of the reader; the CL250 ledger; gates_wave1_moved')
sys.exit(0 if all(results) else 1)
