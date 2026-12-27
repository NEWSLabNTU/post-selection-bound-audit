from pathlib import Path as P
import io,json,sys,hashlib
Z=P(__file__).resolve().parent
T=Z.parents[4]
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
a='wf20261006_a01'
out=(Z/'records/check_hold06.txt').open('x',encoding='utf8')
def eq(k,actual,expect):
    print(k,'observed',actual,'expected',expect,file=out,flush=True)
    if actual!=expect: raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def source(p,d):
    v=p.read_bytes()
    eq(p.name,sha(v),d)
    return v
def log(n,script,sh,status):
    d=L/(str(n)+'_10.4.42.241')
    m=json.loads((d/'meta.json').read_bytes())
    eq('route '+str(n),[m['host'],m['n'],m['rc']],['10.4.42.241',n,status])
    source(Z/script,sh)
    eq('request',sha((d/'request.txt').read_bytes().replace(b'\r\n',b'\n')),sh)
    eq('log',m['request_sha256'],sh)
    err=source(d/'stderr.txt',m['stderr_sha256'])
    eq('stderr',sha(err),'7b956d1c44b61cc5a0d5fb03678821daef308fbb6a05b2a072cfe3eb09bcabdb' if status else sha(b''))
    return source(d/'stdout.txt',m['stdout_sha256'])
eq('10258',log(10258,a+'.sh','d68a13b0717a02c077b743f45c53593bb6bbf54e289803578e0b7fe24df6107a',1),b'')
b=log(10259,'hold06.sh','2660d4a47a21973071832cb23c2b87632a60841d53dbe1105a15b15d00cfa250',0)
eq('10259',sha(b),'067e34c7dc9bc29575f1affb01da0ccb289deb624f21c79cab7da801b766d71f')
f=io.BytesIO(b)
data={};hashes={}
for k in 'first public done intent child terminal consume room admin'.split():
    row=f.readline().decode('ascii').rstrip('\n').split(' ')
    eq(k+' name',row[:2],['WF241',k])
    if row[2:]==['MISSING']:
        hashes[k]=None
        continue
    n=int(row[2])
    raw=f.read(n)
    eq(k+' length',len(raw),n)
    hashes[k]=sha(raw)
    eq(k+' sha',hashes[k],row[3])
    data[k]=json.loads(raw)
    eq(k+' canonical',enc(data[k])==raw,True)
    eq(k+' attempt',data[k]['attempt'],a)
eq('tail',f.read(),b'WF241 END\n')
eq('missing',sorted(set(hashes)-set(data)),['child','consume','first','public'])
d,j,t,r,u=[data[k] for k in ('done','intent','terminal','room','admin')]
eq('done map in both directions',{k:v for k,v in d.items() if k.endswith('_sha')},
   {k+'_sha':v for k,v in hashes.items() if k not in ('done','room')})
eq('admin status',[u['status'],d['status']],['HOLD','HOLD'])
eq('seeds',[d['seed'],r['seed'],u['seed']],[20261006]*3)
eq('terminal intent',t['intent_sha'],hashes['intent'])
eq('terminal linkage',{k:t[k] for k in j if k not in ('utc_s','state')},{k:v for k,v in j.items() if k not in ('utc_s','state')})
eq('outcome',[j['state'],t['state'],t['archive_declaration']],['BEFORE_SPAWN','NOT_INVOKED','UNCONFIRMED'])
eq('no child',[t[k] for k in ('pid','exit_code','signal','wait_status')],[None]*4)
eq('order',j['utc_s']<=r['measured_ns']//10**9<=t['utc_s']<=d['finished_ns']//10**9,True)
eq('room timestamp',j['utc_s']*10**9<=r['measured_ns']<=d['finished_ns'],True)
eq('credit',0<=r['credit']<=70*2**30,True)
eq('net',r['net'],r['available']+r['credit']-94*2**30)
eq('GPU >= 7449',r['free_mib']>=7449,True)
eq('required',r['required'],16*2**30)
eq('insufficient',r['net']<r['required'],True)
I=T/'cl1330_wf241_cuda_issuer'
ticket=source(T/'cl1330_keyan10/wf/out'/(a+'.ticket.json'),'beaf724e665ac630343de273001d6b17b7d8f5e4ebc940c4fe61d1057ca421a8')
x=json.loads(ticket)
eq('ticket',j['ticket_sha'],sha(ticket))
eq('attempt',x['attempt'],a)
eq('issuer arguments',sha(source(I/'arguments.tsv',x['args_sha'])),j['args_sha'])
eq('argv',j['args'],(I/'arguments.tsv').read_bytes().decode('ascii').splitlines()[1].split('\t'))
eq('script',j['script_sha'],json.loads((I/'sign.json').read_bytes())['shell'])
eq('approval',x['approval_sha'],sha(source(T/'cl_mainline_wf241_final_20261220/INDEPENDENT_WF241_r3.md','428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a')))
eq('parent',type(t['parent']) is int and t['parent']>0,True)
eq('valid time',x['issued_s']<=j['utc_s']<=t['utc_s']<x['expires_s'],True)
print('room has frame hash only. done has no room field. shortfall bytes',r['required']-r['net'],file=out)
print('HOLD original number. NOT_INVOKED administrative chain matched. No reuse.',file=out)
print('Administrative links matched, HOLD. Shortfall',r['required']-r['net'])
