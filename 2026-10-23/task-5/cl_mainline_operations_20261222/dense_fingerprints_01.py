"""One local operation on the accepted owner envelope. No network, table, or numeric output."""
import os,sys,json,hashlib,math,re
from pathlib import Path
root=Path(__file__).resolve().parent
dest=root/'records'/'DENSE_FOUR_POINTS24_01.json'
def need(x,name):
    if not x: raise RuntimeError(name)
def sha(x):
    return hashlib.sha256(x).hexdigest()
def pin(name,h):
    p=root/name
    x=p.read_bytes()
    need(sha(x)==h,name)
    return x
def prerequisites():
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and sys.flags.optimize==0,'mode')
    msg=json.loads(pin('OWNER_DENSE_FOUR_20261222.json','e320ed4e43f6fc10ede7f69e02de2b2dde1fa22fbe1237c008a443f0c8e295e1'))['userMessage']
    need(msg['id']=='01a29c64-0b1c-7960-a40a-022ee27b1d02' and msg['type']=='userMessage','owner')
    for name,h,h2 in [('DENSE_SUPPLEMENT_SCOPE_20261222_r3','56752c07dbf8e4dffceaf275bed3b4d1428b16cd07aba2c15033c64820250b0b','7c71ffe571b0a47542cd47d5d701177a12c2591d269758834e828de30f421795'),('DENSE_T1_ADMIN_RECEIPT_20261222_r2','13dad8ae9b6e5527af915127e9005e4132588b71ecbdad063441e0122c7836fa','b36828f47d17d71820d12c7fbeba1777a85d6f421e97de70974d23e238a626cb')]:
        pin(name+'.md',h)
        need(pin('CLAIMS_'+name+'.txt',h2).decode('utf-8-sig').strip().endswith('RESULT: PASS'),'review')
    a=json.loads(pin('records/dense_admin_closed01.txt','baeab284f40cdf9b7c3db4d5f3836eef4b563d2642cfd876f4e3eb5c0608f7c1').decode('utf-8-sig'))
    need(len(a)==8 and all(v is True for v in a.values()),'prerequisite')
    name='dense_admin_closed01.py'
    ref={'__name__':'receipt','__file__':str(root/name)}
    exec(compile(pin(name,'b0bef7ddfafe697d09a774d0d1e0c77db069a1a64e25618041ec96195f08dd01'),str(root/name),'exec'),ref)
    return ref
ss=[20261006,20261007,20261008]
keys={'B':('C_eval','B'),'N6_S0':('N6','B+W4'),'S_S0':('S','B+W1'),'W1':('W1','W1'),'W2':('W2','W2'),'W4':('W4','W4')}
def make(main):
    need(main['passing']==ss and len(main['rows'])==32,'passing')
    out={}
    for i in range(4):
        member=str(ss[i]) if i<3 else 'joint'
        who=([ss[i]] if i<3 else ss)
        for label,row in main['rows'][8*i:8*i+8]:
            need(len(row)==13 and row[:6]==['DenseTNT','3 of three registered seeds pass','F0-29','mm','seed' if i<3 else 'joint',who],'identity')
            tag=row[7]
            if tag in ('W3','B_minus_W3'):continue
            need(tag in keys and keys[tag][1]==label,'tag')
            field=member+'.'+keys[tag][0]
            v=row[8]
            need(field not in out and type(v) in (float,int) and math.isfinite(v) and row[-1]=='available',field)
            out[field]=sha(('DenseTNT-CL1330-T1-a01|F0-29|mm|'+field+'|'+float(v).hex()).encode('ascii'))
    need(len(out)==24,'coverage')
    return json.dumps(out,sort_keys=True,separators=(',',':')).encode('ascii')
def test():
    import copy
    from tempfile import TemporaryDirectory
    inputs={'passing':ss[:],'rows':[]}
    expect={}
    for i in range(4):
        for j,(tag,(field,label)) in enumerate([*keys.items(),('W3',('W3','W3')),('B_minus_W3',('unused','B-W3'))]):
            mm=((-1)**j)*(i*9+j+.000000000006)
            inputs['rows'].append([label,['DenseTNT','3 of three registered seeds pass','F0-29','mm','seed' if i<3 else 'joint',[ss[i]] if i<3 else ss, None if i<3 else 8.,tag,mm,[mm-1,mm+1],0,None,'available']])
            if j<6:
                k=(str(ss[i]) if i<3 else 'joint')+'.'+field
                expect[k]=sha(('|'.join(['DenseTNT-CL1330-T1-a01','F0-29','mm',k,mm.hex()])).encode())
    ok=make(inputs)
    need(json.loads(ok)==expect,'good')
    for idx in (0,1,2,7,8,12):
        x=copy.deepcopy(inputs)
        x['rows'][1][1][idx]={0:'NDPNet',1:'two',2:'F0-36-weight6',7:'S_S0',8:False,12:'absent'}[idx]
        try: make(x)
        except RuntimeError:pass
        else:raise RuntimeError('test')
    for bad in (math.inf,float('nan'),None,'1.2'):
        x=copy.deepcopy(inputs)
        x['rows'][3][1][8]=bad
        try:make(x)
        except RuntimeError:pass
        else:raise RuntimeError('type')
    for i in range(4):
        for j in range(6):
            x=copy.deepcopy(inputs);r=x['rows'][i*8+j][1];r[8]=math.nextafter(r[8],math.inf)
            got=json.loads(make(x));need(sum(v!=expect[k] for k,v in got.items())==1,'one-ulp')
    for idx in (0,1,2):
        x=copy.deepcopy(inputs)
        x['rows'][idx*8],x['rows'][idx*8+8]=x['rows'][idx*8+8],x['rows'][idx*8]
        try:make(x)
        except RuntimeError: pass
        else:raise RuntimeError('seed')
    with TemporaryDirectory() as tmp:
        out=Path(tmp)/'example.json'
        create(out,ok)
        try:create(out,ok)
        except FileExistsError:pass
        else:raise RuntimeError('write')
    print('Synthetic. expected 24 unique values, observed',len(expect),'Single-bit-adjacent changes detected 24/24. 13 wrong tag/seed/type/identity rejected. Existing destination rejected.')
def create(p,b):
    with p.open('x+b') as f:
        need(f.write(b)==len(b),'write')
        f.flush();os.fsync(f.fileno());f.seek(0)
        need(f.read()==b,'verify')
def main():
    ref=prerequisites()
    if sys.argv[1:]==['synthetic']:
        test();return
    need(sys.argv[1:]==['owner-points-only'] and not os.path.lexists(dest),'invocation')
    primary=ref['check_chain']('10458','d2beb1a2881840649248a7bc9b84f8f3f99236b04ee9c49bc0951abaf2ab01fa','e88774da3ae6c1fc849016820a2c45fda588a518e9ef2bedaffefaba56c78631')['primary']
    raw=make(primary)
    create(dest,raw)
    print('accepted primary | references expected=24 observed=24 | no numeric result | bytes',len(raw),'sha256',sha(raw))
if __name__=='__main__':
    try:main()
    except Exception as e:
        print('HOLD',str(e) if type(e) is RuntimeError else type(e).__name__)
        sys.exit(1)
