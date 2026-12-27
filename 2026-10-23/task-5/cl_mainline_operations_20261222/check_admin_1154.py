"""Fixed-time administrative evidence only, 2026-12-22 Taipei. No station calls or protected results."""
if not __debug__:
 raise RuntimeError("Run with assertions enabled")
import json,re,hashlib,csv,collections
from pathlib import Path as P
t=P.cwd()
k=t/'cl1330_keyan10'
dp=t/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
dn=k/'ndp/s5_staged'
b=t/'cl_mainline_five_models_20261222'
w=k/'wf/approval22'
e=t/'cl829_mtr_formal_training_entry/exec'
ma=e/'cl1330_nuplan_pc_20261222'
ml=e/'cl1330_mt/link08prod'
n=t/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_t1_pc'
op=t/'cl_mainline_operations_20261222'
sa=t/'cl131_post_seed2_tools/phase_b/ssh_log'
j=dp/'join30'
def txt(p):return p.read_text('utf-8-sig')
def js(p):return json.loads(txt(p))
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def adm(n,x):
    d=sa/(str(n)+'_10.4.42.241')
    old=js(sa/(str(x)+'_10.4.42.241')/'meta.json')
    m=js(d/'meta.json')
    assert m['request_sha256']==old['request_sha256'] and m['n']==n and m['rc']==0
    assert h(d/'stdout.txt')==m['stdout_sha256'] and (d/'stderr.txt').read_bytes()==b''
    print(n, m['end'], m['stdout_sha256'])
    return txt(d/'stdout.txt').strip()
st=json.loads(adm(10441,10439).split(' ',1)[1])
assert st['state']=='active' and st['pid']==2704514 and st['tick']==44988465
assert [st['done']['closed-2026100'+x] for x in '678']==[True,True,False] and all(st['done']['reserve-2026100'+x] for x in '678')
old,oldcpu=map(json.loads,adm(10440,10440).splitlines())
now,cp=map(json.loads,adm(10442,10440).splitlines())
assert len({old['context'],now['context'],cp['context'],oldcpu['context']})==1 and old['grant_sha']==now['grant_sha']
for i,row in cp['processes'].items():
 prev=oldcpu['processes'][i]
 assert row['pid']==prev['pid'] and row['tick']==prev['tick']
 print("5-process check, raw tick increase",i,row["cpu_ticks"]-prev["cpu_ticks"])
assert cp['processes']['T1']['pid']==st['pid'] and cp['processes']['T1']['tick']==st['tick']
gp=dn/'code/retained107/GROUPS_CL1318.tsv'
groups=[]
for line in txt(gp).splitlines()[1:]:
 x,s,jj,a,kk,bb,q,ee=line.split('\t')
 groups.append([int(jj),a,int(kk),int(bb)])
assert len(groups)==107
groups.sort(key=lambda x:(x[0] or 20,x[3],x[1],x[2]))
done=[ [g for g in groups if g[0]==int(i)].index(v['group']) for i,v in sorted(now['latest'].items()) ]
print("Bound for internal groups only",done, sum(done),[(i,v['group']) for i,v in now['latest'].items()],len(now['exits']))
def getmt(stamp):
 buf=txt(ml/('phaseC08_'+stamp+'.out'))
 assert js(ml/('phaseC08_'+stamp+'.status'))[-1]==0
 assert "PARENT 4021607 True" in buf and "certificate_produce 3217429 True" in buf
 return int(re.search(r'TIME (\d+)',buf)[1])/1e9, *map(int,re.search(r'COUNT certificate (\d+) (\d+)',buf).groups())
t0,w0,c0=getmt("1118")
t1,w1,c1=getmt("1153")
print(w1,c1,c1/3150786*100,(c1-c0)/(t1-t0))
number="MT07NU118_20261222_A01"
issue=k/"mt/nuplan07_case"/("issue_"+number)
r0="mt07_"+number+"_"
log=e/"eval_4090_118_20261212/records"
a=log/(r0+'admin02.txt')
assert h(a)=="d3538eee54acddb5bf15233864acca224ff3ac59a3052c0e042d96bd517a0354"
data=txt(a).splitlines()
assert int(js(issue/'S001.json')['stage'])==3 and js(issue/'ticket')==js(issue/'S001.json')['ticket']
assert js(issue/'ticket')['grant']==h(op/'MTR07_DEV_CHECK_A01_r2.md') and js(issue/'ticket')['number']==number
assert "GPU-911e7491-9515-5b40-860a-2a3e24c60be8" in data[4]
assert "3.start regular file 2026-12-22 11:52:58." in data[6]
assert all(line.startswith('not visible ') for line in data[7:10]) and all(k in l for k,l in zip(['3.exit','3.done','STOP'],data[7:10]))
assert all('/gpu1_cert_off_s07 directory' in l for l in data[10:12])
print("118 S001 stage=3, start file 11:52:58, spool+control visible at 11:54:28, no completion inferred.")
