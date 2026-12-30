"""PC receipt only after a separately authorized, uniquely named read. No scores or raw details."""
from datetime import datetime,timedelta
from pathlib import Path
import json,hashlib,contextlib,sys,traceback
W=Path(__file__).resolve().parent
R=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01_flags01.txt')
Q=W/'READ_D01_FLAGS.sh'
PIN='247a73c51d1ea743ae1c5bcf1afc33259bb43f87699dd53b7c22ac915e6ebd6b'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,t):
    print(k,'observed',v,'expected',t,flush=True)
    if v!=t:raise ValueError(k)
def check(pin,wrapper):
    eq('wrapper',int(wrapper),0)
    eq('candidate',sha(Q.read_bytes()),PIN)
    b=R.read_bytes()
    eq('transcript',sha(b),pin)
    lines=b.decode().splitlines()
    eq('length',len(lines),10)
    eq('original shell',lines[1:5],['SCRIPT '+str(Q),'SCRIPT_SHA256 '+PIN,'--- remote output ---','1'])
    eq('closed',lines[6:9],['','--- end ---','SSH_EXIT 0'])
    eq('clock',[s.split(' ',1)[0] for s in (lines[0],lines[9])],['PC_START','PC_END'])
    a,z=(datetime.fromisoformat(s.split(' ',1)[1]) for s in (lines[0],lines[9]))
    eq('time',a<=z and a.utcoffset()==z.utcoffset()==timedelta(hours=8),True)
    print(lines[0],lines[9])
    tag,payload=lines[5].split(' ',1)
    eq('response type',tag,'D01_FLAGS')
    v=json.loads(payload)
    eq('original serialization',json.dumps(v,allow_nan=False,sort_keys=True)==payload,True)
    eq('admin fields only',list(v)==['rules','stage','status'],True)
    eq('same stop',[v['stage'],v['status']],['D01','verified_stop'])
    bits=v['rules']
    keys=['D1','D2','D3','D4']
    eq('preserved order',list(bits),keys)
    eq('native booleans',all(type(bits[k]) is bool for k in keys),True)
    eq('original aggregate',all(bits.values()),False)
    eq('raw unchanged',sha(R.read_bytes()),pin)
    print('Projection matches. Original booleans only in authorized receipt line 6. No authorization to continue.')
if __name__=='__main__':
    with (W/'records/receive_flags.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:check(*sys.argv[1:])
        except Exception:traceback.print_exc();sys.exit(1)
