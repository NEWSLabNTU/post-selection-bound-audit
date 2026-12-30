"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7667": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_FIXTURE_29N.md",
  "84e127626b496a3200c448b0294529b46b68f69662da344bf59a2437cbcae3e1"
 ],
 "C7668": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_FIXTURE_29N.txt",
  "e001298d1ba819d4fd9cce453b41f5b0c4b65ed8bf8cdb58bd1c8b2f31d644c5"
 ],
 "C7669": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_fixture.py",
  "24299773bf6a246445ee6a413c9ce9d239350ce5f0c79ff5ef6f27365839766e"
 ],
 "C7670": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_fixture.txt",
  "7dbe0ae02389ccdddd4dc96ac08e201f0dd86c148c16ba603e3d7df83f86e1b9"
 ],
 "C7671": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/MODE_REASON_29N.txt",
  "d11c22d1cdc70c75fcdd0b6bd51de921a887594619d593f437b33b15efea3451"
 ],
 "C7672": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/check_mode_29n.py",
  "a07a161f81233ba69205ba33a209d5c451c308014ee1d0a6e9367a2de1313706"
 ],
 "C7655": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/judge_count_29n.py",
  "8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81"
 ],
 "C7659": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/judge_count_29n.txt",
  "a3c965be2b428bd65a6e0537ad8a4bc77988b77d9660d2b447725a1b76a8e87c"
 ],
 "C7660": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit_second_29n.txt",
  "fa24aaa6530b389e054f451ad4cf773be635b11542e28a39afff41df8a9d8e0d"
 ],
 "C7661": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/source_entry_diag.py",
  "7693f9c847a921c97586f4b6efa7a058d99bd78857db0a7a40a5ea6d00a2a02a"
 ],
 "C7662": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/source_entry_diag.txt",
  "065b3a8b7042ed642dff07e50f84581458710e20c5623d6626924948b9ce7781"
 ],
 "C7657": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/verify_count_diff.txt",
  "3142ac18e48642b0b2cfda854eb7fd8b289eb045c416e7e023f8cb3a2e30836b"
 ],
 "C7630": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "C7650": [
  "cl_mainline_coord_resume_20261226/takeover/RECOVERY_PC_PRIMARY_29N_r2.md",
  "a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709"
 ],
 "C7651": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt",
  "01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288"
 ],
 "C7616": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C5907": [
  "cl_mainline_coord_resume_20261226/takeover/diag_29n_capacity_raw.py",
  "e4981b6ec563b3ed9f2c353433c731885c40b6e2057b04956c262c27e48dea67"
 ],
 "C5908": [
  "cl_mainline_coord_resume_20261226/takeover/records/diag_29n_capacity_raw.txt",
  "fc19a53b42d7304bdf2a141444d234a0bf507d781c1873c1aad9acf8a0165dd2"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/mode_delta.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import difflib
    me()
    doc=pair('C7667','C7668')
    pair('C7630','C7631')
    pair('C7650','C7651')
    for k in ('C7669','C7670','C7671','C7661','C7662','C7657'):raw(k)
    groups=dict(C5806='C7600',C5834='C7616',C5840='C7630',C5841='C7631',C5886='C7650',C5887='C7651',C5904='C7655',C5905='C7659',C5906='C7660')
    items=[r.split(' | ') for r in doc if re.match('^C[0-9]+ [|] ',r)]
    eq('fixture claims',len(items),16)
    for x,t,p,h in items:
        k=groups.get(x,x)
        eq(x,(t,p,h),('sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]))
        raw(k)
    eq('prior entry failure',lines('C7659')[-1],"complete entry observed (5, 'HOLD') expected (0, 'P06_CAPACITY_29N_ONLY')")
    eq('previous terminal',json.loads(raw('C7660'))['exit_code'],1)
    eq('same field in local diagnostic','def access(name,dir_fd,**kw)' in lines('C7662')[21],True)
    eq('same fault traced by reviewer',lines('C5908')[14],"TypeError: access() got multiple values for argument 'dir_fd'")
    eq('diagnostic checks',lines('C5908')[-1],'ACCEPTED_CHECK 4')
    eq('same request in reviewer trace',lines('C5908')[1],'C5834 observed '+pins['C7616'][1]+' expected '+pins['C7616'][1])
    a=raw('C7655').decode()
    b=raw('C7672').decode()
    delta=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='judge_count_29n.py',tofile='check_mode_29n.py',n=1))
    with (W/'records/fixture_mode.diff').open('x',encoding='utf-8',newline='\n') as f:f.write(delta)
    log('diff',delta)
    eq('old signature at 125',a.splitlines()[124].strip(),'def access(name,dir_fd,**kw):')
    eq('only exclusive path and signature change',a.replace('records/judge_count_29n.txt','records/check_mode_29n.txt').replace('def access(name,dir_fd,**kw):','def access(name,mode,*,dir_fd,**kw):')==b,True)
    eq('raw protected remainder',a.splitlines(True)[125:]==b.splitlines(True)[125:],True)
    me()
    log('RESULT: PASS')
