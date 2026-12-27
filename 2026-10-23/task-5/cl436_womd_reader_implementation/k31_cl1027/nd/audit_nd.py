"""Read only the named PC source files and projected label-free identity tables. Run from T5."""
from hashlib import sha256
from pathlib import Path
import json
import re

base = Path('cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep')
nd = Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath')
work = base / 'post_checkpoint_executor/work'
dev = Path('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr')
docs = {
    'r2': (base / 'analysis_spec/REVIEWED_WOMD_ANALYSIS_SPEC_r2.md', [(1,6),(22,28),(34,46),(52,61),(67,72)]),
    'r3': (nd / 'contract_r3/DRAFT_CONTRACT_R3_20261211.md', [(266,276)]),
    'review': (Path('cl1026_contract_r3_review/REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md'), [(16,19),(35,79)]),
    'draft2': (nd / 'contract_r3/DRAFT_CONTRACT_R3_20261212_r2.md', [(1,3),(200,200),(227,229),(293,299)]),
    'inputs': (dev / 'inputs.py', [(14,14),(35,49),(74,113)]),
    'scoring': (dev / 'scoring.py', [(26,58),(79,81)]),
    'provider': (dev / 'provider.py', [(81,112),(211,218),(286,305)]),
    'build': (work / 'build_native.py', [(16,19),(38,61)]),
    'actions': (work / 'shared_actions.py', [(1,12)]),
    'identity': (work / 'readback_118_r3.py', [(10,19),(24,32)]),
    'counts': (Path('cl991_ndpnet_densetnt_prescoring_proposal/outputs/K31_COUNTS.txt'), [(1,9)]),
    'manifest': (Path('cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json'), [])
}
for key, path in {
    'common': work / 'predict_ledger_r4.py',
    'dense': base / 'first_seed_ledger/prep133/predict_ledger_133.py',
    'dense08': nd / 'dense08_ledger/entry_s08/predict_ledger_133.py',
    'ndp_draft': base / 'first_seed_ledger/predict_ledger_243_ndpnet_next_progress_DRAFT.py'
}.items():
    docs[key] = (path, [(38,40),(53,63),(78,87),(95,109),(122,126)])

def check(item, actual, expected):
    print(item, 'observed', actual, 'expected', expected, 'equal', actual == expected)
    if actual != expected:
        raise ValueError(item)

def raw(path):
    data = path.read_bytes()
    print('SOURCE', path.as_posix(), sha256(data).hexdigest())
    return data.decode('utf-8-sig')

text = {}
for key, (path, spans) in docs.items():
    text[key] = raw(path)
    for i, line in enumerate(text[key].splitlines(), 1):
        if any(lo <= i <= hi for lo, hi in spans):
            print(key, i, line)

for alias in ('dense','dense08','ndp_draft'):
    for line_number in (59,60,61,62,63,107,108,109):
        check((alias,line_number), text[alias].splitlines()[line_number-1].strip(),
              text['common'].splitlines()[line_number-1].strip())

bindings = re.findall(r"'([0-9a-f]{64})'", text['identity'].splitlines()[9])
tables = []
check('table bindings', len(bindings), 3)
for path, digest in zip([work / 'final_evidence_r4/native/windows.jsonl', work / 'indexes/stage0/windows.jsonl',
                         work / 'indexes/cache/WINDOWS.jsonl'], bindings):
    data = raw(path)
    check(path.name, sha256(path.read_bytes()).hexdigest(), digest)
    tables.append([json.loads(line) for line in data.splitlines()])
native, stage, cache = tables
check('signed dev35 stage0 digest', bindings[1] in text['manifest'], True)
check('pre-native distinct IDs', len({row['scenario_id'] for row in stage}),5867)
check('cache distinct superset_index',len({row['superset_index'] for row in cache}),5858)
check('native/cache ordered windows',[r['window_id'] for r in native] == [r['scenario_id'] for r in cache], True)
check('native distinct IDs',len({r['window_id'] for r in native}),5858)
by = {row['scenario_id']: row for row in stage}
n_d = n_o = n_r = eligible = inconsistent = wide = 0
for row in native:
    ref = by[row['window_id']]
    ids = [int(ref['sdc_id'])]+[int(t['track_id']) for t in ref['context']+ref['outside']]
    n = len(row['roster']) - 1
    L = len(row['outside'])
    n_d += n
    n_o += n
    n_r += n*L
    eligible += L > 0
    wide += L >= 32
    inconsistent += int(row['roster'] != ids[:32] or row['outside'] != ids[32:] or row['anchor'] != 20
                        or row['actions'] != 1+2*n+n*L or row['sdc_id'] != ids[0])
check('roster/anchor/count discrepancies', inconsistent, 0)
check('eligible', eligible,3247)
check('31 occupied on eligible', sorted({len(row['roster'])-1 for row in native if row['outside']}),[31])
check('31-slot D/R/O windows and actions', [len(native),n_d,n_r,n_o,len(native)+n_d+n_r+n_o],
      [int(x) for x in re.findall(r'\b\d+\b', text['counts'].splitlines()[2])])
check('U32 windows',wide,1121)
print('END')

