"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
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
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/source_entry_diag.txt').open('x',encoding='utf-8') as out:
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
    me()
    pair('C7630','C7631')
    pair('C7650','C7651')
    for k,tokens in [('C7616',('os.access(','except Exception:', 'unverified_capacity','raise SystemExit(5)','def sample(','probe(path,table)','round29(table,sample','result = collect()')),
                     ('C7655',('def access(','access=access','def trial(','rc,v,calls=trial()','complete entry','exec(main,ns)','except SystemExit','ns[\'os\']')),
                     ('C7659',('dictionary count','original static review','complete entry')),('C7660',('exit_code',))]:
        # Read original source and bytes only. No import, trial, invocation or simulated call.
        for i,line in enumerate(raw(k).splitlines(keepends=True),1):
            if any(t.encode('ascii') in line for t in tokens):log('raw',k,i,repr(line))
    me()
