"""Recount saved same-arm numerical evidence independently; finalize reading roles."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
IMPL = T5 / 'cl770_cl417_eval_implementation/cl770_amendment01_impl'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))

def save(path, value):
    with path.open('x', encoding='utf-8') as out:
        json.dump(value, out, indent=2, ensure_ascii=False)
        out.write('\n')

def main():
    print('SCRIPT', sha(Path(__file__)))
    output = []
    base = IMPL / 'records/parent_acceptance_03/same_arm_synthetic'
    for arm in ('M_X','M_Y'):
        score, fixture, sliced = (base / (arm + suffix) for suffix in ('_score','_fixture','_slice'))
        windows = rows(score / 'score/windows.csv')
        actions = rows(score / 'score/actions.csv')
        by_window = {w['window_id']: [] for w in windows}
        for a in actions:
            by_window[a['window_id']].append(a)
        ev = rows(fixture / 'features/eval_windows.csv')
        wi = rows(fixture / 'features/windows_index.csv')
        arrays = {name:np.load(sliced/(name+'.npy'), allow_pickle=False) for name in ('JS0','D','Gdel')}
        store = np.load(score / 'store.npz', allow_pickle=False)
        assert np.array_equal(np.array([float(a['J_top1_mm']) for a in actions]),store['top1_ade'])
        assert np.array_equal(np.array([float(a['minADE_mm']) for a in actions]),store['min_ade'])
        assert np.array_equal(np.array([int(a['top1_mode']) for a in actions]),store['top1_mode'])
        maxdiff = dict(J=0.,H=0.,Hdel=0.)
        for pos, (w,e) in enumerate(zip(windows,ev)):
            assert w['window_id'] == e['window_id']
            aa = by_window[w['window_id']]
            j0 = float(w['J_S0_mm'])
            replacements = [j0-float(a['J_top1_mm']) for a in aa if int(a['a_type']) == 2]
            deletions = [j0-float(a['J_top1_mm']) for a in aa if int(a['a_type']) == 1]
            actual = dict(J=j0,H=max([0.,*replacements]),Hdel=max([0.,*deletions]) if int(w['N_w']) > 14 else 0.)
            ref = dict(J=float(arrays['JS0'][0,pos]),H=0.,Hdel=0.)
            if int(e['widx']) >= 0:
                k = int(e['widx']); f=wi[k]; off=int(f['row_offset']); n=int(f['n_rows'])
                ref.update(H=max(0.,float(arrays['D'][0,off:off+n].max())),Hdel=max(0.,float(arrays['Gdel'][0,k*14:(k+1)*14].max())))
            for q in maxdiff:
                maxdiff[q] = max(maxdiff[q],abs(actual[q]-ref[q]))
            if int(w['N_w']) <= 14:
                assert actual['H'] == actual['Hdel'] == ref['H'] == ref['Hdel'] == 0
        assert max(maxdiff.values()) <= 1e-9
        output.append(dict(arm=arm,windows=len(windows),actions=len(actions),max_abs_diff_mm=maxdiff,
                           exact_store_score_match=True,structural_zero_exact=True))
    print('INDEPENDENT_B4',json.dumps(output,sort_keys=True))
    # Reading inventory is a role record, not a claim that a hash computation is a human full read.
    full = [*sorted((IMPL/'amendment01').glob('*.py')),
            *[IMPL/f for f in ('REPORT_IMPLEMENTATION_r2.md','IMPLEMENTATION_LOCK_r2.json','CANDIDATE_CONFIG_TEMPLATE_r2.json',
                'DESIGN_IMPLEMENTATION_DELTA_DRAFT.md','WALK_IMPLEMENTATION_DRAFT_r2.md','EVIDENCE_IMPLEMENTATION_DRAFT.md',
                'ACCEPTANCE_IMPLEMENTATION.md','ACCEPTANCE_STATISTICS.md','ACCEPTANCE_SAME_ARM.md','ACCEPTANCE_SAME_ARM_R2.md',
                'STATISTICS_API.md','tests/test_release.py','tests/test_statistics.py','tests/test_same_arm_v2.py',
                'run_acceptance.py','verify_input_bindings.py','build_delivery_assets.py','audit_scope.py',
                'records/parent_acceptance_03/pre_run.json','records/parent_acceptance_03/RESULTS.json','records/SCOPE_AUDIT.json')],
            *[T5/f for f in ('cl169_seed3_posthoc_replication/cl169_store.py','cl173_label_converter/code/cl173/convert.py',
                'cl173_label_converter/code/cl173/common.py','cl131_post_seed2_tools/tools/cl131/scoring.py',
                'cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py',
                'cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5_reports.py',
                'cl770_cl417_eval_implementation/cl770_resume_01/b_eval/metrics.py')]]
    inventory = [dict(path=str(p.relative_to(T5)),sha256=sha(p),lines=len(p.read_text(encoding='utf-8').splitlines()),
                      role='premise',reading='full source read') for p in full]
    inherited = ['cl857_cl417_handoff_session_2/gate_cl844/GATE_CL844_CODE_REVIEW.md',
                 'cl857_cl417_handoff_session_2/gate_cl844/DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md',
                 'cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md',
                 'cl844_cl417_design_amendment_01/AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md',
                 'cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md',
                 'cl770_cl417_eval_implementation/RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md']
    inventory += [dict(path=f,sha256=sha(T5/f),role='governing / reviewer constraint',
                       reading='full read inherited at identical digest; operative constraints reread this gate') for f in inherited]
    context = ['cl770_cl417_eval_implementation/cl770_supp02b/REPORT_CL770_SUPP02B.md',
               'cl770_cl417_eval_implementation/cl770_resume_01/REPORT_CL770_B_AND_C.md']
    incidental = ['cl770_cl417_eval_implementation/cl770_amendment01_impl/STATISTICS_API.md',
                  'cl857_cl417_handoff_session_2/gate_cl844/DISPATCH_CL770_IMPLEMENTATION_DRAFT.md']
    samples = {}
    for key, candidates in [('executor_context',context),('reviewer_incidental',incidental)]:
        selected = min(candidates, key=lambda f:sha(T5/f))
        samples[key] = dict(path=selected,sha256=sha(T5/selected),selection='lowest SHA in explicitly listed role population')
    save(HERE/'READING_ROLES.json',dict(files=inventory,samples=samples,
        raw_evidence='All 3198 manifest byte bindings checked. Assertion rows parsed in full; numerical arrays recomputed here. 51 projected commands read in full. Large additive diff regenerated and matched exactly.',
        closed_by_role='Other unchanged baseline source files inherit prior full source review at the input-bindings digests; tooling transcripts/old receipts support scope and history, not scientific validity.',
        open='Real provider/loader/site/data identities are not accessed; complete terminal receipt adapter remains an implementation gap. No local unresolved premise is used to approve a runtime.'))
    print('READING_SAMPLES', json.dumps(samples,ensure_ascii=False,sort_keys=True))
    print('RECOMPUTATION_COMPLETED')

if __name__ == '__main__':
    main()
