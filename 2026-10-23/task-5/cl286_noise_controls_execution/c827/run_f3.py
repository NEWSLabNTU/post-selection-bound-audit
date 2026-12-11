"""F3 uses the CL822 F1 fault only, then a later A2 timeout in generation one."""
from pathlib import Path
import base64
import p14_small_native_cl562 as d
D=Path(__file__).resolve().parent
PREPARE="""import sys,os
from pathlib import Path
root=Path(os.environ['CL286_P14_BUNDLE']);sys.path.insert(0,str(root))
import p14_prepare_remote as p
p.approval(starting=True);p.install_io_guard(root);(root/'preparation_records').mkdir();cases=root/'cases';cases.mkdir()
case=cases/'F1';case.mkdir();(case/'data').mkdir()
cfg,binding=p.build_small(case);p.enforce_resources(cfg);p.publish_case(case,cfg,binding)
"""


def main():
    approval=D/'APPROVAL.json'
    a,plan=d.gate(approval,starting=True)
    inventory=d.load(D/'BEFORE_RUN.json')
    for p,h in inventory['files'].items():
        assert d.sha(D/p)==h,p
    rec=D/'run_records';rec.mkdir()
    host=d.ssh_argv(plan);key=d.sha(approval)
    d.run_saved(host+['nvidia-smi'],'00_nvidia_smi',rec)
    cmd=d.remote_command(plan,key,'-',[base64.b64encode(approval.read_bytes()).decode()])
    d.run_saved(host+[cmd],'01_upload',rec,(D/'p14_upload_small_cl562.py').read_bytes())
    raw=d.run_saved(host+[d.remote_command(plan,key,'-c',[PREPARE])],'02_prepare_only_F3',rec)
    info=d.parsed(raw,'P14_PREPARED ')
    assert info['case']=='F1' and info['root']==plan['remote_root']+'/cases/F1'
    d.local_case(info,plan,a)
    d.case_main('F1',approval)


if __name__=='__main__':
    main()
