"""Bind both continuation intervals, original step records, executable hashes and final launcher evidence."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import s06_receipt_audit as audit

task=audit.task
records=audit.records
new=records/'S06_TRANSFER_03'


def main(final_log, full_check):
    for key in ['S06_TRANSFER_02','S06_TRANSFER_03']:
        audit.session=records/key
        audit.audit_relay()
    for source in ['exec/s06_resume_after_publish.py','exec/s06_guard_three_intervals.py',
                   'exec/s06_publish_time_diagnosis.sh','exec/s06_read_full_241.sh','exec/s06_closeout.py']:
        p=task/source
        print('SUPPLEMENTARY SOURCE',source,sha256(p.read_bytes()).hexdigest())
        for i,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1):
            hits=re.findall(r'\b(?:sudo|rm|rmdir|mv|kill|pkill|mkdir|unlink|renameat2|fsync|open|write)\b',line)
            if hits: print('operation',i,hits,line[:120])
    current_calls={4352:'exec/s06_publish_time_diagnosis.sh',4359:'exec/s05_run_full_241.sh',
                   4409:'exec/s06_read_full_241.sh',full_check:'exec/s05_full_audit_241.sh',
                   final_log:'exec/s06_final_evidence_241.sh'}
    for n,source in current_calls.items():
        d=task.parent/audit.wrappers['241']/f'{n:04d}_10.4.42.241'
        m=audit.read(d/'meta.json')
        assert m['rc']==0 and sha256((task/source).read_bytes()).hexdigest()==m['request_sha256']
        for field in ('stdout','stderr'):
            data=(d/(field+'.txt')).read_bytes()
            assert sha256(data).hexdigest()==m[field+'_sha256']
            print('STANDALONE',n,m['start'],m['end'],source,field,'lines',len(data.splitlines()),m[field+'_sha256'])
    audit.collect(final_log)
    bound=audit.read(records/'candidate_01_manifest.json')
    for p in ['scoring_entries','preconditions','access_io','registered_scores','f3_inputs','rehearse','verify_pair','final_relay_check']:
        name=p+'.py'
        h=sha256((task/'exec'/name).read_bytes()).hexdigest()
        print('CANDIDATE',name,'expected',bound[name],'observed',h)
        assert h==bound[name]
    inv=audit.read(records/'S04_TRANSFER_01/inventory.json')
    hashes=audit.read(new/'source_sha256.json')
    assert set(hashes)=={row['role']+'/'+row['name'] for row in inv}
    for role in ('pair_formal','pair_certificate','formal','partial'):
        items=[r for r in inv if r['role']==role]
        print('LEDGER',role,'files',len(items),'bytes',sum(r['size'] for r in items),
              'INDEX',hashes.get(role+'/INDEX.json'),'HEADER',hashes.get(role+'/HEADER.json'))
    manifest_sha=sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()
    print('MANIFEST',len(hashes),manifest_sha)
    partial=audit.read(records/'S06_paired_run_01_PARTIAL_TRANSFER_ACCEPTANCE.json')
    launch=audit.read(records/'S06_paired_run_01_actual_partial_818.launch.json')
    print('PARTIAL',partial,'RC',launch['rc'],'last exception',launch['stderr'].strip().splitlines()[-1])
    assert partial['verified_manifest_sha256']==manifest_sha
    print('PLAN AND SUPPLEMENTS')
    for p in sorted(task.glob('SUPPLEMENT_0[1-6]_*.md')):
        print(p.name,sha256(p.read_bytes()).hexdigest())
    plan=task/'ACCEPTANCE_PLAN_CL812_S04_S05_CANDIDATE_01.md'
    print(plan.name,sha256(plan.read_bytes()).hexdigest())


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('receipts',type=int)
    cli.add_argument('check',type=int)
    a=cli.parse_args()
    main(a.receipts,a.check)
