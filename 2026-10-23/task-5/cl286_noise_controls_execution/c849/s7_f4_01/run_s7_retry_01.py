"""Attended S7 sequence. Every original return is retained; no automatic resend."""
from pathlib import Path
import argparse,base64,json,sys,hashlib,shutil
import native_driver as d
R=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser();p.add_argument('--approval',required=True);args=p.parse_args()
    a,plan=d.gate(args.approval,starting=True)
    rec=R/'ssh_records_retry_01';rec.mkdir()
    # The first actual SSH command is nvidia-smi, before upload or any case entry.
    d.run_saved(d.ssh_argv(plan)+['nvidia-smi'],'00_nvidia_smi',rec)
    probe=d.remote_command(plan,d.sha(args.approval),'-')
    output=d.run_saved(d.ssh_argv(plan)+[probe],'01_readonly_preconditions',rec,(R/'remote_readonly_probe.py').read_bytes())
    assert output.rstrip().endswith('READONLY_PRECONDITIONS_PASS')
    d.gate(args.approval,starting=True)
    command=d.remote_command(plan,d.sha(args.approval),'-',[base64.b64encode(Path(args.approval).read_bytes()).decode()])
    d.run_saved(d.ssh_argv(plan)+[command],'02_upload_once',rec,(R/'p14_upload_small_cl562.py').read_bytes())
    output=d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,d.sha(args.approval),plan['remote_root']+'/p14_prepare_remote.py')],'03_prepare_once',rec)
    infos=[json.loads(line[len('P14_PREPARED '):]) for line in output.splitlines() if line.startswith('P14_PREPARED ')]
    assert [i['case'] for i in infos]==plan['cases']
    for info in infos:
        d.gate(args.approval,starting=True)
        if info['case']=='F4main':
            # main witness does not use the desktop controller, journal or a role access.
            d.save(R/'records/F4main_PREPARED.json',{k:v for k,v in info.items() if k!='archive_base64'})
            d.run_saved(d.ssh_argv(plan)+[d.remote_command(plan,d.sha(args.approval),info['root']+'/f4_main_driver.py')],'F4main',rec)
        else:
            d.local_case(info,plan,a)
            d.run_saved([sys.executable,'-B',str(R/'native_driver.py'),'--approval',str(Path(args.approval).resolve()),'--case',info['case']],info['case'],rec)
    d.save(R/'records/ALL_F4_RESULT.json',dict(passed=True,cases=plan['cases'],production_release=False,formal_truth=False))
if __name__=='__main__':main()
