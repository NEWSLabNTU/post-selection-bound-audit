"""Build inputs from named saved records only. No candidate or target code imports."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
C849 = HERE.parent
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    return json.loads(p.read_bytes())
def witness(p):
    rows = [json.loads(line.split(' ',1)[1]) for line in p.read_text().splitlines() if line.startswith('F4_WITNESS ')]
    if len(rows)!=1:raise ValueError(str(p))
    return rows[0]
def main():
    s7=C849/'s7_f4_01'
    s9=C849/'s9_ack_contract_01'
    original=s7/'ssh_records_retry_01/03_prepare_once.stdout.txt'
    saved=[json.loads(row.split(' ',1)[1]) for row in original.read_text().splitlines() if row.startswith('P14_PREPARED ')]
    m,=[r for r in saved if r['case']=='F4main']
    records={}
    for case,count in dict(F4a=2,F4b=2,F4c=3,F4d=2,F4e=3,F4old=1).items():
        for g in range(1,count+1):
            if case=='F4a' and g==1:
                p=C849/'s8_f4_01/records/CLOSEOUT.json'
                row=read(p)['cases'][0]['generations'][0]
            else:
                p=s9/'future_records'/case/f'witness_g{g}.stdout.txt'
                row=witness(p)
            launch=row['launch']
            if launch['generation']!=g or row['exit_checks'][-1]!={'pid':False,'group':False,'starter':False}:raise ValueError(str(p))
            records[f'{case}.g{g}']={**{k:launch[k] for k in ('pid','boot_id','uid','start_ticks','process_group','session')},'exit':row['exit_checks'][-1],'source':p.relative_to(C849).as_posix(),'source_sha256':digest(p)}
    after=s9/'future_ssh_records/F4main.after.json'
    error=s9/'future_ssh_records/F4main.stderr.txt'
    if read(after)['rc']!=1 or "module '__main__' has no attribute '__file__'" not in error.read_text():raise ValueError('F4main original diagnosis')
    historical={'case_root':m['root'],'members':m['members'],'bindings_sha256':m['bindings_sha256'],'original_prepare_sha256':digest(original),'approval_sha256':digest(s7/'APPROVAL.json')}
    prior={'generations':records,'F4main':{'stage':'main_identity_before_child_creation','role_child_created':False,'after_sha256':digest(after),'stderr_sha256':digest(error),'direct_launcher_exit':1,'launcher_pid':None}}
    with (HERE/'PRECHECK_INPUTS.json').open('x',encoding='utf-8',newline='\n') as f:json.dump({'historical':historical,'prior_processes':prior},f,sort_keys=True,indent=2);f.write('\n')
if __name__=='__main__':main()

