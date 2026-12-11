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
    roles=['A1','A2','A3']+[r+str(i) for i in range(1,7) for r in ('B','C')]
    evidence={}
    for role in roles:
        stem='%03d_%s'%(t.FileJournal.sequence(role),role)
        paths={k:run/(role+'.'+k+'.json') for k in ('draft','opened','actual','interrupted','acknowledged')}
        paths.update(envelope=run/'journal'/(stem+'.receipt.json'),ack=run/'journal'/(stem+'.ack.json'))
        row={k:hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None for k,p in paths.items()}
        if row['actual']:
            doc=t.load(paths['actual']);row.update(status=doc['status'],opens=doc['opens'],closes=doc['closes'])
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
    first=root/'inputs/data/N2'/t.AN.SEEDS[0]/'0'
    archived=list(first.glob('cross_attempt_history/*/staging/F4_PARTIAL.txt'))
    # Where make_inputs puts the synthetic DATA directory can vary with the saved fixture.
    cfg=t.load(root/'amendment04/config.json')
    first=Path(cfg['paths']['data'])/'N2'/t.AN.SEEDS[0]/'0'
    archived=list(first.glob('cross_attempt_history/*/staging/F4_PARTIAL.txt'))
    checks=sorted(p.name for p in run.glob('cross_*.completed.json'))
    print('F4_WITNESS '+json.dumps(dict(terminal=term,launch=launch,exit_checks=attempts,roles=evidence,spawns=spawns,observations=observations,crosses=checks,archived=[str(p) for p in archived],report_sha=t.digest(run/'REPORT_CL286.md') if (run/'REPORT_CL286.md').is_file() else None)),flush=True)
if __name__=='__main__':main()
