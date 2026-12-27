"""Independent PC purpose one. No access service, actual inputs or score branch."""
import sys, hashlib, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from synthetic_common import D, T5, ES, definitions, bind, outputs, np
from wfledger.storage import canonical, digest, file_sha
import ego_scorer as scorer

scorer.load_eligibility(T5 / 'cl999_heldout_protected_build_prep/exec_build/registered/eligibility_v1_0_1.py')
gate = definitions(T5 / 'cl149_seed2_usability_gate/cl149_gate.py',
                   ['identity', 'wid_of', 'run_gate'], np=np, BlindRefused=ValueError)
fixtures = definitions(ES / 'tests/test_ego_scorer.py', ['fixture'],
                       np=np, hashlib=hashlib, json=json, ES=scorer)
formal = digest(b'F3 synthetic ledger')
bind(formal)
from f3_inputs import six_kept
from scoring_entries import persist_json
from f3_native06_pc import append_native


def case(passed):
    root, copy = outputs(D / ('f3_pass' if passed else 'f3_fail'))
    rows, records, authority, predictions = fixtures.fixture(
        [('v'+str(i), 'day', 'r'+str(i), x) for i, x in enumerate([1, 1, 4, 7])])
    hist, model, fake = {}, {}, {}
    for i, row in enumerate(rows[:3]):
        key = gate.identity(row)
        h = records[key]
        if i == 2:
            alternate = np.array([int(j % 2 == 0) for j in range(21)])
            h['history_valid'] = alternate
            authority[key]['scenario']['tracks']['ego']['state']['valid'][:21] = alternate
        if passed:
            h['center_gt_trajs'][:, 1] = 1
        fake[gate.wid_of(row)] = (h['center_gt_trajs'], h['center_gt_trajs_mask'])
        hist[key] = {k:h[k] for k in ('history_xy', 'history_valid')}
        t = np.zeros((64,30,2), np.float32)
        t[:6] = predictions[key]['trajectories'][:, :30]
        p = np.zeros(64, np.float32)
        p[0] = 1
        model[key] = six_kept(t, p, 0, [5,3,1,0,2,4])
    asm = dict(eval_list=rows, hist=hist, model_outputs=model, authority=authority,
               identities_sha256=digest(canonical([gate.identity(x) for x in rows])))
    calls = []
    class Sim:
        gate = True
        def get(self, key):
            calls.append(key)
            return fake[key]
    result, count = gate.run_gate(scorer, asm, Sim())
    metrics = result['minimum_usability_gate']
    out = dict(purpose='minimum_usability_gate', formal_sha256=formal, split='synthetic',
               passed=metrics['passed'], identities_sha256=asm['identities_sha256'],
               read_windows=count, constructed=False, rehearsal_list=True, comparisons=metrics['comparisons'])
    persist_json(root, copy, 'F3.json', out)
    pin = file_sha(root / 'F3.json')
    good, bad = append_native(result, out, root, copy)
    assert len(good) == 2 and not bad and calls == list(fake) and count == 3
    assert metrics['passed'] is passed and len(metrics['comparisons']) == 2
    name = 'F3_NATIVE_MATCHED.json'
    assert file_sha(root / name) == file_sha(copy / name)
    record = json.loads((root / name).read_bytes())
    assert record['f3_sha256'] == pin == file_sha(root / 'F3.json') == file_sha(copy / 'F3.json')
    assert record['passed'] is passed and record['paired_windows'] == 2 and record['excluded_from_pair'] == 1
    assert record['n_days'] == record['n_recordings'] == record['n_windows'] == 3
    assert record['mean_top1_ade_mm'] == (1000 if passed else 2000)
    print('PASS synthetic F3 expected_gate=',passed,'listed=4 matched=3 paired=2 calls=3 extra_get=0',
          'mean_mm=',record['mean_top1_ade_mm'],'F3_unchanged=',pin,'addendum=',file_sha(root / name))


case(True)
case(False)
print('Simulated purposes per fixture: F3=1 scoring=0. No real access or grant.')
