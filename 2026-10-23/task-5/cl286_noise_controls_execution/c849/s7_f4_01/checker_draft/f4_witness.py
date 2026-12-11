"""Observe native checkpoint eligibility and role outputs in the fresh synthetic case."""
from pathlib import Path
import hashlib
import json
import sys
import time
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'amendment04'))
from p14_common import approval,install_io_guard
from cl822_scope import install_scope
def main():
    approval()
    install_scope(root)
    install_io_guard(root)
    import cl286_truth as t
    run=root/'truth_run_01'
    term=t.load(run/'terminal.json')
    launch=t.load(run/'launch.json')
    assert term['generation']==launch['generation'] and term['run_id']==launch['run_id']=='truth_run_01'
    attempts=[]
    for _ in range(20):
        status=dict(pid=t.same_process(launch),group=t.group_present(launch),starter=t.starter_present(run,launch))
        attempts.append(status)
        if not any(status.values()):break
        time.sleep(1)
    assert not any(status.values()),attempts
    assert Path(t.__file__).resolve()==root/'amendment04/cl286_truth.py'
    from cl286_runtime import __file__ as runtime_file
    assert Path(runtime_file).resolve()==root/'amendment04/cl286_runtime.py'
    source={k:t.digest(root/'amendment04'/k) for k in ('cl286_truth.py','cl286_runtime.py','manifest.json')}
    roles=['A1','A2','A3']+[r+str(i) for i in range(1,7) for r in ('B','C')]
    evidence={}
    for role in roles:
        stem='%03d_%s'%(t.FileJournal.sequence(role),role)
        paths={k:run/(role+'.'+k+'.json') for k in ('draft','opened','actual','interrupted','acknowledged')}
        paths.update(envelope=run/'journal'/(stem+'.receipt.json'),ack=run/'journal'/(stem+'.ack.json'))
        row={k:hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None for k,p in paths.items()}
        if row['actual']:
            doc=t.load(paths['actual']);row.update(status=doc['status'],opens=doc['opens'],closes=doc['closes'])
        if row['actual']:
            row['payload']=doc
            row['envelope_record']=t.load(paths['envelope']) if row['envelope'] else None
            row['ack_record']=t.load(paths['ack']) if row['ack'] else None
            row['acknowledged_record']=t.load(paths['acknowledged']) if row['acknowledged'] else None
            reference=run/(role+'.result.json'); ref=t.load(reference)
            p=Path(ref['path'])
            assert p.resolve().is_relative_to(root) and p==p.resolve()
            row['reference_digest']=t.digest(reference);row['reduced_digest']=t.digest(p)
            assert ref['role']==role and ref['sha256']==doc['resume_result_sha256']==row['reduced_digest']
        if row['ack']:
            row['number']=t.load(paths['ack'])['acknowledgement']['number']
        if role=='A2' and row['actual']:
            reference=run/'A2.result.json'
            obj=t.load(reference)
            data=Path(obj['path'])
            assert data.is_relative_to(root) and not data.is_symlink()
            row.update(three=[data.stat().st_size,reference.stat().st_size,paths['actual'].stat().st_size],raw=doc.get('raw_gains'))
        evidence[role]=row
    file=root/'F4_OBSERVATIONS.jsonl'
    observations=[json.loads(line) for line in file.read_text().splitlines()] if file.exists() else []
    spawns=[json.loads(line)['role'] for line in (root/'ROLE_SPAWNS.jsonl').read_text().splitlines()]
    cfg=t.load(root/'amendment04/config.json')
    data=Path(cfg['paths']['data']).resolve()
    assert data.is_relative_to(root)
    first=data/'N2'/t.AN.SEEDS[0]/'0'
    archived=list(first.glob('cross_attempt_history/*/staging/F4_PARTIAL.txt'))
    for p in archived:assert p.resolve().is_relative_to(root)
    archive_digests=[t.digest(p) for p in archived]
    partial=first/'staging/F4_PARTIAL.txt'
    attempts_files=sorted((run/'cross_1.attempts').glob('*.json'))
    attempt_digests=[t.digest(p) for p in attempts_files]
    cross1=t.load(run/'cross_1.completed.json') if (run/'cross_1.completed.json').is_file() else None
    checks=sorted(p.name for p in run.glob('cross_*.completed.json'))
    print('F4_WITNESS '+json.dumps(dict(terminal=term,launch=launch,source=source,archive_digests=archive_digests,partial_digest=t.digest(partial) if partial.is_file() else None,attempt_digests=attempt_digests,cross1=cross1,exit_checks=attempts,roles=evidence,spawns=spawns,observations=observations,crosses=checks,archived=[str(p) for p in archived],report_sha=t.digest(run/'REPORT_CL286.md') if (run/'REPORT_CL286.md').is_file() else None)),flush=True)
if __name__=='__main__':main()
