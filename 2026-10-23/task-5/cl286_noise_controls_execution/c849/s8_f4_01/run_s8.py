"""Attended reuse of the exact S7 prepared cases; no uploader/preparer calls."""
from pathlib import Path
import argparse,sys,json
import native_driver as d
R=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);args=p.parse_args()
    a,plan=d.gate(args.approval,starting=True)
    rec=R/'ssh_records';rec.mkdir()
    d.run_saved(d.ssh_argv(plan)+['nvidia-smi'],'00_nvidia_smi',rec)
    out=d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,d.sha(args.approval),'-')],'01_prepared_readback',rec,(R/'remote_readonly_probe.py').read_bytes())
    assert out.rstrip().endswith('READONLY_PRECONDITIONS_PASS')
    infos=d.prepared_records();assert [i['case'] for i in infos]==plan['cases']
    for info in infos:
        a,plan=d.gate(args.approval,starting=True)
        if info['case']=='F4main':
            d.save(R/'records/F4main_PREPARED.json',{k:v for k,v in info.items() if k!='archive_base64'})
            d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,d.sha(args.approval),info['root']+'/f4_main_driver.py')],'F4main',rec)
        else:
            d.local_case(info,plan,a)
            d.run_saved([sys.executable,'-B',str(R/'native_driver.py'),'--approval',str(Path(args.approval).resolve()),'--case',info['case']],info['case'],rec)
    d.save(R/'records/ALL_F4_RESULT.json',dict(passed=True,cases=plan['cases'],production_release=False))
if __name__=='__main__':main()
