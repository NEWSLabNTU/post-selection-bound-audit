"""Read-only independent closure of FIX02 hashes, raw checks and actual witnesses."""
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys

T5 = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
FIX = T5 / 'cl770_cl417_eval_implementation/cl770_amendment01_fix_02'
OLD = FIX.with_name('cl770_amendment01_fix_01')
Q = ('J', 'H', 'Hdel')
ARMS = ('M_X', 'M_Y')
ROWS = []

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def load(p):
    return json.loads(p.read_bytes())

def check(name, observed, expected):
    assert observed == expected, (name, observed, expected)
    ROWS.append(dict(item=name, observed=observed, expected=expected))
    print('PASS', name, json.dumps(observed, ensure_ascii=False), flush=True)

def pin(root, ref):
    p = root / ref['path']
    assert p.resolve().is_relative_to(root.resolve()) and not p.is_symlink()
    assert sha(p) == ref['sha256'], p
    return load(p)

def main():
    check('report', sha(FIX/'REPORT_FIX02_r2.md'), '8f4ce939c1fbacb6408b68186e1fc2550058ae277aea52032a49790865a01603')
    manifest = (FIX/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    for line in manifest:
        expected, name = line.split('  ',1)
        path = FIX/name
        assert path.resolve().is_relative_to(FIX) and not path.is_symlink()
        assert sha(path) == expected, name
    check('manifest_mismatches', 0, 0)
    check('manifest_count', len(manifest), len(manifest))
    lock = load(FIX/'IMPLEMENTATION_LOCK_FIX02.json')
    oldlock = load(OLD/'IMPLEMENTATION_LOCK_FIX01.json')
    for name,value in lock['implementation_files'].items():
        assert sha(FIX/'amendment01'/name)==value
    changed = sorted(name for name,value in lock['implementation_files'].items() if oldlock['implementation_files'][name]!=value)
    check('production_changes', changed, ['evidence.py','workflow.py'])
    for row in lock['original_sources']:
        assert sha(T5/row['path'])==row['sha256']
    check('upstream_count',len(lock['original_sources']),38)
    binding=load(FIX/'records/input_bindings.json')
    for name,value in binding['baseline_sources'].items(): assert sha(OLD/name)==value
    check('inherited_sources',len(binding['baseline_sources']),30)
    for row in list(binding['input_claims'].values())+binding['final_receipts']:
        assert sha(T5/row['path'])==row['sha256']
    for row in binding['line_claims'].values():
        assert row['expected_substring'] in (T5/row['path']).read_text(encoding='utf-8').splitlines()[row['line']-1]
    before=load(FIX/'records/baseline_01/pre_run.json')
    after=load(FIX/'records/acceptance_01/pre_run.json')
    check('baseline_final_changed', sorted(k for k,v in before['files'].items() if after['files'][k]!=v),
          ['amendment01/evidence.py','amendment01/workflow.py'])
    for name,value in after['files'].items(): assert sha(FIX/name)==value
    check('plan_kept', before['plan_sha256'], after['plan_sha256'])
    for name in changed: assert sha(FIX/'records/baseline_sources'/name)==oldlock['implementation_files'][name]
    diff=''
    for name in ['amendment01/evidence.py','amendment01/workflow.py','synthetic/provider_fix02.py','tests/test_fix02_f3_terminal.py','run_acceptance_fix02.py']:
        old=(OLD/name).read_text(encoding='utf-8').splitlines(True) if name.startswith('amendment01/') else []
        diff+=''.join(difflib.unified_diff(old,(FIX/name).read_text(encoding='utf-8').splitlines(True),fromfile='a/'+name if old else '/dev/null',tofile='b/'+name))
    check('exact_diff',diff==(FIX/'IMPLEMENTATION_FIX02.diff').read_text(encoding='utf-8'),True)
    for run, counts in [('baseline_01',[32]),('acceptance_01',[210,28]),('reviewer_acceptance_01',[210,28])]:
        root=FIX/'records'/run
        result=load(root/'RESULTS.json')
        assert result['before_after_sources_equal'] and sha(root/'pre_run.json')==result['pre_run_sha256']
        pre=load(root/'pre_run.json')
        assert pre['plan_sha256']==after['plan_sha256']
        if run!='baseline_01': assert pre['files']==after['files']
        parsed_counts=[]
        for i,row in enumerate(result['results']):
            assert row['rc']==0 and row['stderr_bytes']==0
            out=root/f'{i:02d}.stdout.txt';err=root/f'{i:02d}.stderr.txt'
            assert sha(out)==row['stdout_sha256'] and sha(err)==row['stderr_sha256'] and err.stat().st_size==0
            parsed=[json.loads(x[6:]) for x in out.read_text(encoding='utf-8').splitlines() if x.startswith('CHECK ')]
            mismatch=[x['label'] for x in parsed if x['observed']!=x['expected']]
            assert mismatch==(['fail_x:registered_terminal'] if run=='baseline_01' else [])
            parsed_counts.append(len(parsed))
        check(run+'_raw_counts', parsed_counts, counts)
    expected={'pass':('available',['direction_qualified','precision_not_met','precision_not_met']),
              'wait':('waiting_start',['provisional']*3),
              'fail_x':('unavailable',['repeat_unavailable']*3),
              'fail_y':('unavailable',['repeat_unavailable']*3),
              'no_support':('unavailable',['repeat_unavailable']*3),
              'mixed':('integrity_stop',None),'first_fail':('pending',None)}
    sys.path.insert(0,str(FIX))
    from amendment01.evidence import verify_pair
    for run in ('acceptance_01','reviewer_acceptance_01'):
        cases=FIX/'records'/run/'cases'
        first_sha=sha(cases/'pass/first_pair_intervals.json')
        witness_count=0
        for case,want in expected.items():
            root=cases/case
            request=load(root/'request.json')
            invocation=load(root/'invocation.json')
            assert sha(root/'request.json')==invocation['request_sha256']
            assert invocation['command'][-1]==invocation['request_sha256']
            assert Path(invocation['command'][5])==FIX/'entry.py'
            if case not in ('mixed','first_fail'):
                report=load(root/'terminal_report.json')
                check(run+'/'+case, [report['provenance']['second_state'],[report['metrics'][q]['main_statement']['branch'] for q in Q]],list(want))
            else:
                assert not (root/'terminal_report.json').exists()
                check(run+'/'+case,load(root/'cli.stdout.txt')['status'],want[0])
            if case!='first_fail':
                assert sha(root/'first_pair_intervals.json')==first_sha
                dec=load(root/'trigger_control/decision.json');idx=load(root/'first_pair_index.json')
                assert dec['gate_receipts']=={a:{s:r['sha256'] for s,r in v.items()} for a,v in idx.items()}
                assert load(root/'entry_control/public_decision.json')=={'append':True}
            for pair in ('first','second'):
                ip=root/f'{pair}_pair_index.json'
                if not ip.exists():continue
                idx=load(ip); status=load(root/f'entry_control/{pair}_status.json')
                candidates=load(root/f'{pair}_candidates.json')
                result=verify_pair(root,candidates,idx,lock['implementation_sha256'],status['inputs_sha256'],expected_seed=20261007 if pair=='first' else 20261008)
                assert result.state==status['state'] and result.f3_failures==status['f3_failures']
                for arm,stages in idx.items():
                    for stage,ref in stages.items():
                        receipt=pin(root,ref)
                        process=pin(root,receipt['artifacts']['raw_process'])
                        assert process['producer_source_sha256']==lock['implementation_files']['workflow.py']
                        assert process['implementation_sha256']==lock['implementation_sha256']
                        assert process['provider']==request['provider'] and process['rc']==0
                        witness_count+=1
            if case in ('fail_x','fail_y','no_support'):
                idx=load(root/'second_pair_index.json'); derived={}
                for arm in ARMS:
                    receipt=pin(root,idx[arm]['f3']);raw=pin(root,receipt['artifacts']['f3_result'])
                    failures={}
                    for name,c in raw['minimum_usability_gate']['comparisons'].items():
                        if not c['computable']:
                            assert c['mean_mm'] is None and c['upper_mm'] is None
                            failures[name]={'kind':'not_computable','reason':c['reason']}
                        elif not(c['mean_mm']<0 and c['upper_mm']<0):
                            reason='upper_not_below_zero' if c['mean_mm']<0 else 'mean_not_below_zero' if c['upper_mm']<0 else 'mean_and_upper_not_below_zero'
                            failures[name]={'kind':'threshold_not_met','reason':reason}
                    if failures: derived[arm]={'receipt':idx[arm]['f3'],'result':receipt['artifacts']['f3_result'],'comparisons':failures}
                    assert 'score' not in idx[arm] and not(root/'second'/arm/'score').exists()
                    claims=[x for x in (root/'registry').iterdir() if load(x/'claim.json')['identity']['seed']==20261008 and load(x/'claim.json')['identity']['arm']==arm]
                    assert len(claims)==1
                    claimroot=claims[0]
                    assert load(claimroot/'claim.json')['purpose']=='minimum_usability_gate'
                    assert load(claimroot/'f3_started.json')['state']=='spent'
                    assert load(claimroot/'f3_completed.json')['result_sha256']==receipt['artifacts']['f3_result']['sha256']
                assert report['provenance']['second_f3_failures']==derived
                for q in Q:
                    st=report['metrics'][q]['main_statement']
                    assert st['main_sentence']=='已触发，重复不可用，方向未定' and st['final'] and st['direction'] is None
                    for arm,failure in derived.items():
                        assert arm in st['reason']
                        for comp,cause in failure['comparisons'].items():assert comp in st['reason'] and cause['reason'] in st['reason']
        check(run+'_stage_witnesses',witness_count,104)
    for name in ('REPORT_FIX02_r2','DESIGN_FIX02_DELTA_DRAFT','WALK_FIX02_DELTA_DRAFT','EVIDENCE_FIX02_DELTA_DRAFT_r2'):
        lines=(FIX/f'CLAIMS_{name}.txt').read_text(encoding='utf-8-sig').splitlines()
        assert lines[-1]=='RESULT: PASS' and lines[1]=='draft sha256 after fill: '+sha(FIX/(name+'.md'))
    check('four_final_document_receipts',4,4)
    with (HERE/'AUDIT_RESULTS.json').open('x',encoding='utf-8') as f:json.dump(ROWS,f,ensure_ascii=False,indent=2)
    print('AUDIT_FIX02_PASS',len(ROWS),flush=True)

if __name__=='__main__':main()
