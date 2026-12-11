"""Real catalog CLI synthetic faults; no real input data opened."""
import copy,hashlib,json,subprocess,sys,uuid
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[4]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,sort_keys=True));return dict(path=str(p),sha256=sha(p))
def main():
    out=ROOT/'test-evidence'/('RC1_'+uuid.uuid4().hex[:8]);out.mkdir();frozen=[];ledgers={}
    for role in ('D0','V0','A'):
        parent=role+'_synthetic_parent';frozen.append(dict(role=role,parent_log=parent))
        receipt=write(out/(role+'_receipt.json'),dict(schema='skillformer_parent_engineering_receipt_v2',contract_id='SF-OBS-BOUNDARY-20261026-v1',status='ENGINEERING_ACCEPTED',role=role,parent_log=parent,numeric_arrays_read_by_receipt=False))
        entry=dict(parent_log=parent,state='NOT_STARTED' if role=='D0' else 'ENGINEERING_ACCEPTED',attempt_history=[dict(terminal_record=dict(receipt,kind='parent_receipt'))])
        ledgers[role]=write(out/(role+'_ledger.json'),dict(role=role,contract_id='SF-OBS-BOUNDARY-20261026-v1',entries=[entry]))
    sources=dict(schema='skillformer_partial_read2_catalog_sources_v1',snapshot_at_utc='2026-11-03T00:00:00+00:00',frozen_scope=write(out/'scope.json',dict(parents=frozen)),ledgers=ledgers)
    cases=[]
    for case in ('positive','receipt_sha','duplicate','B_scope','unknown_state'):
        s=copy.deepcopy(sources)
        if case in ('receipt_sha','duplicate','unknown_state'):
            v=json.loads(Path(ledgers['V0']['path']).read_bytes())
            if case=='receipt_sha':v['entries'][0]['attempt_history'][0]['terminal_record']['sha256']='0'*64
            elif case=='duplicate':v['entries']*=2
            else:v['entries'][0]['state']='UNKNOWN'
            s['ledgers']['V0']=write(out/(case+'_ledger.json'),v)
        elif case=='B_scope':s['frozen_scope']=write(out/'B_scope.json',dict(parents=frozen+[dict(role='B',parent_log='forbidden')]))
        sp=write(out/(case+'_sources.json'),s);target=out/(case+'_output')
        r=subprocess.run([sys.executable,'-I','-B',str(HERE/'prepare_partial_read2_catalog_v1.py'),'--sources',sp['path'],'--sources-sha256',sp['sha256'],'--out',str(target)],capture_output=True,timeout=30)
        (out/(case+'.out')).write_bytes(r.stdout);(out/(case+'.err')).write_bytes(r.stderr)
        assert r.returncode==(0 if case=='positive' else 2),(case,r.stderr)
        if case=='positive':
            catalog=json.loads((target/'READ2_PARTIAL_CATALOG_NOT_EXECUTABLE_V1.json').read_bytes())
            assert next(x for x in catalog['receipts'] if x['role']=='D0')['path'] is None
            assert json.loads((target/'CATALOG_STATUS_V1.json').read_bytes())['executable'] is False
        else:assert not target.exists()
        cases.append([case,r.returncode])
    write(out/'TEST_RESULT.json',dict(status='PASS_LOCAL_ONLY',cases=cases,server_connected=False,real_data_arrays_read=False,policy_modified=False))
    print(out)
if __name__=='__main__':main()
