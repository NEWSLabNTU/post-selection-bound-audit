"""CL1001 P3/P4 on 241, derived from the 06 full-pair fixture (cl812 records/DEC05_fixture.sh, fixture.py) and run with
the seed-bound bundle (candidate_01 on PYTHONPATH; scoring from score_mask_01 as 06's real scoring ran).
usage: python -Bu p4_fixture.py MODE CONFIG.json CONFIG_SHA256
MODE prod_a1  : P3. Production A1 in dev mode from the seed's formal ledger (no H5 is opened in A1), then the P1 runtime
                must-fail case: the same bundle given seed 06's formal ledger in dev mode must be refused.
MODE fixture  : P4 part 1. Synthetic targets (matched windows = formal Top-1 forecast, others zero; 06 rule), private
                registration/unlocks/log, A1 then F3 on synthetic targets; F3 must pass; A1 must equal production A1.
MODE refusals : P2/P4 must-fail cases, each refused before reservation (log bytes unchanged, no output directory):
                06 RANK with this seed's formal; F3 receipt with passed=false; certificate INDEX of seed 06.
MODE score    : P4 part 2. Scoring over both full ledgers with score_mask_01/scoring_entries.py (06 synthetic.sh form).
CONFIG keys: certificate_sha256, groups {path, sha256}, receipts_dir, construct_receipts (bool), production_a1_dir,
             seed06 {formal {path, sha256}, rank {path, sha256}, certificate {path, sha256}}, score_entry (path)."""
from copy import deepcopy
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

from rehearse import BUNDLE, ROOT, F3_INPUTS, FORMAL_SHA, ref, read, new, invoke, stamp_input
from preconditions import ledger_from, window_set_sha256
from f3_inputs import load_sources
from wfledger.storage import digest, file_sha
import h5py
import numpy as np

mode, cfg_path, cfg_sha = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
assert hashlib.sha256(cfg_path.read_bytes()).hexdigest() == cfg_sha, 'config digest differs'
C = json.loads(cfg_path.read_bytes())
inputs = ROOT / 'pair_01'
run = inputs / 'run'
formal = dict(path=str(ROOT / 'ledgers/formal'), sha256=FORMAL_SHA)
CACHE = '/home/thsxw/cl788/full01_20261130_s05/full/cache'


def launch(root, name, entry, mode_, req, success=True):
    """Same receipt shape as rehearse.invoke, with an explicit entry file (score_mask_01 for scoring)."""
    request = new(root / (name + '.request.json'), req)
    p = subprocess.run([sys.executable, '-B', entry, mode_, request['path'], request['sha256']], capture_output=True)
    rec = dict(request=request, mode=mode_, entry=entry, entry_sha256=file_sha(entry), rc=p.returncode,
               expected_success=success, stdout=p.stdout.decode(), stderr=p.stderr.decode())
    new(root / (name + '.launch.json'), rec)
    print('LAUNCH', name, mode_, 'expected success', success, 'observed rc', p.returncode, flush=True)
    if success != (p.returncode == 0):
        raise ValueError(f'launcher result differs: {name}: ' + rec['stderr'][-1000:])
    return rec


if mode == 'prod_a1':
    d = ROOT / C['production_a1_dir']
    d.mkdir()
    req = dict(split='dev', formal=formal, cache=CACHE, f3_inputs=ref(F3_INPUTS), rehearsal_list=False,
               destination=str(d / 'A1.primary'), backup=str(d / 'A1.backup'))
    launch(d, 'A1', str(BUNDLE / 'scoring_entries.py'), 'a1', req)
    a1 = read(d / 'A1.primary/A1.json')
    print('PRODUCTION_A1', file_sha(d / 'A1.primary/A1.json'), 'identities', a1['identities_sha256'], flush=True)
    bad = dict(req, formal=C['seed06']['formal'], destination=str(d / 'refuse_06_formal.primary'), backup=str(d / 'refuse_06_formal.backup'))
    r = launch(d, 'refuse_06_formal', str(BUNDLE / 'scoring_entries.py'), 'a1', bad, success=False)
    assert 'production requires the registered' in r['stderr'] and not (d / 'refuse_06_formal.primary').exists()
    print('P1_RUNTIME_REFUSAL caught', r['stderr'].strip().splitlines()[-1], flush=True)
elif mode == 'fixture':
    run.mkdir(mode=0o700)
    ledger = ledger_from(formal, 'formal')
    groups = C['groups']
    assert ref(groups['path'])['sha256'] == groups['sha256']
    names = read(groups['path'])
    assert len(names) == len(ledger.windows) == 2915 and set(names) == {r['window_id'] for r in ledger.windows}
    _, _, _, matched, _ = load_sources(read(F3_INPUTS))
    with h5py.File(run / 'synthetic.h5', 'x') as h:
        for row in ledger.windows:
            gt = np.zeros((60, 4), dtype=np.float32)
            if row['key']['recording_id'] in matched:
                t, p, top = ledger.read_predictions(row)
                gt[:, :2] = t[0, top[0], :, :2]
            group = h.create_group(names[row['window_id']])
            group.create_dataset('center_gt_trajs', data=gt)
            group.create_dataset('center_gt_trajs_mask', data=np.ones(60, dtype=bool))
    (run / 'ACCESS_LOG.md').write_bytes((BUNDLE / 'log-format.md').read_bytes())
    seed = C['seed']
    reg = new(run / 'registration.json', dict(split='synthetic', seed=seed, purpose='CL1001 full pair'))
    unlocks = {k: new(run / (k + '.unlock.json'), dict(registration_sha256=reg['sha256'], registration_path=reg['path'],
               purpose=k, phrase='DEV-UNBLIND:' + k + ':' + reg['sha256'], constructed=True)) for k in ('minimum_usability_gate', 'scoring')}
    if C['construct_receipts']:
        # Constructed receipts inside the run root (admitted only in synthetic mode, preconditions.py line 45).
        ws = window_set_sha256(ledger)
        binding = dict(seed=seed, checkpoint_sha256=ledger.header['model']['checkpoint_sha256'], formal_sha256=FORMAL_SHA,
                       cache_sha256=ledger.header['cache_sha256'], input_window_set_sha256=ws, code_sha256=file_sha(BUNDLE / 'run_cl807.py'))
        counts = Counter(a['kind'] for m in ledger.windows for a in m['actions'])
        receipts = {}
        for gate, ev in [('RANK', dict(counts)), ('B10', dict(informative=1, order_sha256=digest(b'synthetic order'), raw_sha256=digest(b'synthetic raw')))]:
            receipts[gate] = new(run / ('constructed_' + gate + '.json'), dict(gate=gate, status='pass', binding=binding, window_set_sha256=ws,
                                 scope='production', evidence=ev, constructed='构造，只供演练'))
    else:
        receipts = {k: ref(inputs / ('production_' + k + '.json')) for k in ('RANK', 'B10')}
    cfg = dict(formal=formal, run_root=str(run), split='synthetic', groups=groups, unlocks=unlocks,
               h5_path=str(run / 'synthetic.h5'), h5_sha256=ref(run / 'synthetic.h5')['sha256'], log=str(run / 'ACCESS_LOG.md'),
               f3_inputs=ref(F3_INPUTS), rehearsal_list=False, cache=CACHE, receipts=receipts)
    invoke(run, 'A1', 'a1', stamp_input(deepcopy(cfg), run, 'A1'))
    cfg['a1'] = ref(run / 'A1.primary/A1.json')
    prod = ref(ROOT / C['production_a1_dir'] / 'A1.primary/A1.json')
    print('A1 fixture', cfg['a1']['sha256'], 'production', prod['sha256'], flush=True)
    assert cfg['a1']['sha256'] == prod['sha256']
    cfg['identities_sha256'] = read(cfg['a1']['path'])['identities_sha256']
    invoke(run, 'F3', 'f3', stamp_input(deepcopy(cfg), run, 'F3'))
    cfg['receipts']['F3'] = ref(run / 'F3.primary/F3.json')
    assert read(cfg['receipts']['F3']['path'])['passed'] is True
    cfg.update(certificate=dict(path=str(inputs / 'ledger'), sha256=C['certificate_sha256']), packing=ref(inputs / 'compare/RECEIPT.json'))
    cfg['receipts']['disposition'] = ref(inputs / 'access_check.json')
    new(run / 'base.json', cfg)
    print('FIXTURE_DONE', file_sha(run / 'base.json'), flush=True)
elif mode == 'refusals':
    cfg = read(run / 'base.json')
    entry = C['score_entry']
    cases = []
    bad = deepcopy(cfg)
    bad['receipts']['RANK'] = C['seed06']['rank']
    cases.append(('rank06_with_this_formal', 'f3', bad, 'RANK'))
    bad = deepcopy(cfg)
    f3 = read(cfg['receipts']['F3']['path'])
    bad['receipts']['F3'] = new(run / 'F3_passed_false.json', dict(f3, passed=False, constructed='构造，只供演练'))
    cases.append(('f3_passed_false', 'score', bad, 'F3 pass'))
    bad = deepcopy(cfg)
    bad['certificate'] = C['seed06']['certificate']
    cases.append(('certificate_of_seed06', 'score', bad, 'packing'))
    for name, mode_, req, word in cases:
        before = file_sha(run / 'ACCESS_LOG.md')
        rec = launch(run, 'refuse_' + name, entry if mode_ == 'score' else str(BUNDLE / 'scoring_entries.py'), mode_,
                     stamp_input(req, run, 'refuse_' + name), success=False)
        last = rec['stderr'].strip().splitlines()[-1]
        held = file_sha(run / 'ACCESS_LOG.md') == before and not (run / ('refuse_' + name + '.primary')).exists()
        print('REFUSAL', name, 'log unchanged and no output' if held else 'CONSUMED', '|', last, flush=True)
        assert held
elif mode == 'score':
    cfg = read(run / 'base.json')
    launch(run, 'score', C['score_entry'], 'score', stamp_input(cfg, run, 'score'))
    print('SCORE_DONE', flush=True)
else:
    raise SystemExit('unknown mode')
