"""One-file private registration candidate. Local staging only. No repository calls."""
import datetime, hashlib, os, re, stat, sys
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
M=T/'cl_mainline_operations_20261222'
NAME='PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md'
TITLE='CL1330_Wayformer_nuPlan_7b_final_addendum_v1'
DEST=D/'staging'/TITLE
BASE='5c74e345095d0bb36a3beab1b0944e7a9f93b20e'
def need(test):
    if not test: raise ValueError('single-file handoff')
def source(p,digest):
    need(p.resolve(strict=True)==p and stat.S_ISREG(p.lstat().st_mode) and p.stat().st_nlink==1)
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==digest)
    return b
def one(pin,*,prepare=False):
    need(re.fullmatch('[0-9a-f]{64}',pin))
    last=source(D.parent/'timestamp_cal_pc01/registration_cal_01.txt','1f3119ff105925941af82ad86e9bc70ae4499c30e37de2cbd10075b06938d483')
    need(last.splitlines()[-1].endswith(b'INDEPENDENT_CLONE_PASS '+BASE.encode('ascii')))
    source(M/'WF7B_CAL_RECEIPT_20261222_r2.md','ca86e351191a5934f1811636e92c48adc4ac1971f33158dfc5388265873d441b')
    raw=source(M/NAME,pin)
    need(BASE[:12] in raw.decode('utf-8') and 'e1cbf1856df7' in raw.decode('utf-8'))
    if prepare:
        need(not os.path.lexists(DEST))
        DEST.mkdir(parents=True,exist_ok=False)
        with (DEST/NAME).open('xb') as f:
            need(f.write(raw)==len(raw))
            f.flush()
            os.fsync(f.fileno())
    need(DEST.resolve(strict=True)==DEST and list(DEST.iterdir())==[DEST/NAME])
    need(source(DEST/NAME,pin)==raw)
    print('PRIOR_RECEIPT',BASE)
    print('SINGLE_FILE',TITLE+'/'+NAME,len(raw),pin)
    return {TITLE+'/'+NAME:raw}
if __name__=='__main__':
    need(len(sys.argv)==3 and sys.argv[1] in ('prepare','verify'))
    one(sys.argv[2],prepare=sys.argv[1]=='prepare')
    print('PC ONLY, no repository or network',datetime.datetime.now().astimezone().isoformat())
