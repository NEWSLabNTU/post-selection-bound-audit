"""Dormant attended entry for a separately approved future session."""
from pathlib import Path
import argparse
import datetime
import os
import sys
import native_driver as d
from driver_contract import HERE,OLD,S7,S8,CASES,need,read_prior

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--future-authorization',required=True,type=Path)
    parser.add_argument('--future-authorization-sha',required=True)
    args=parser.parse_args()
    os.environ['CL849_FUTURE_AUTH']=str(args.future_authorization.resolve())
    os.environ['CL849_FUTURE_AUTH_SHA']=args.future_authorization_sha
    approval=S7/'APPROVAL.json'
    remote_key=d.sha(approval)
    _,plan=d.gate(approval,starting=True)
    prior=read_prior()
    rec=HERE/'future_ssh_records'
    rec.mkdir()
    (HERE/'future_records').mkdir()
    info=d.prepared_records()
    need(tuple(i['case'] for i in info)==CASES,'case order')
    need(d.load(OLD/'PREPARED.json')==info[0],'retained F4a preparation')
    need((OLD/'records/synthetic_log_g1.md').read_bytes()==(OLD/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').read_bytes(),'journal departure before continuation')
    d.run_saved(d.ssh_argv(plan)+['nvidia-smi'],'00_nvidia_smi',rec)
    d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,remote_key,'-')],'01_current_readback',rec,(HERE/'fresh_probe.py').read_bytes())
    d.check_fresh()
    for i,item in enumerate(info):
        d.gate(approval,starting=True)
        name=item['case']
        if i:
            prior_result=HERE/'future_records'/CASES[i-1]/'F4_RESULT.json'
            need(prior_result.is_file() and d.load(prior_result).get('passed') is True,'prior case not accepted')
        if name=='F4main':
            d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,remote_key,item['root']+'/f4_main_driver.py')],name,rec)
        else:
            if name!='F4a':d.local_case(item,plan,None)
            d.run_saved([sys.executable,'-B',str(HERE/'native_driver.py'),'--approval',str(approval),'--case',name],name,rec)
    d.save(HERE/'future_records/ALL_F4_RESULT.json',dict(passed=True,cases=list(CASES)))

if __name__=='__main__':
    main()
