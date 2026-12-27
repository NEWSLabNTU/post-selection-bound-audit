"""PC public synthetic fixtures. No real service, tickets, or experiment paths."""
from pathlib import Path
import hashlib,sys,os,io,tempfile,json,struct
import numpy as np
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
Q=ROOT/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt'
A=HERE.parent/'addenda'
assert not sys.flags.optimize and sys.flags.isolated and sys.flags.dont_write_bytecode
sha=lambda x:hashlib.sha256(x).hexdigest()
def short(p,pin,mark):
    buf=p.read_bytes()
    assert sha(buf)==pin and buf.count(mark)==1
    d={'__file__':str(p),'__name__':'fixture_only'}
    exec(compile(buf.split(mark)[0],str(p),'exec'),d)
    return d
u=short(Q/'a13_22/chain.py','1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f',b'h=host.Host(')
load=u['load']
arms=load('six_post',ROOT/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/six_pc/six_r2.py','2d3380bbf43d14123f3fa9f80ad4aa18c61e85829c8c829f0bbea8605a63e52c')
after=load('after',A/'after_host22.py','93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d')
pr=load('pred',A/'predictions22.py','cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00')
choice=load('choice',Q/'choice22/choice_r2.py','598be300f1aff40f0e2bf39b0751cc331160c5996860f346cd9c9dd67b119624')
ret=load('ret',HERE/'retain_r2.py','a9a0e3a2401b76de9c680980f522511d24882e16412e599fdabf98874b62e4a9')
post=load('post',HERE/'post.py','be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7')
pk,urows=u['pk'],u['rows']
def encode(z):
    def unique(pairs):
        d=dict(pairs)
        assert len(d)==len(pairs)
        return d
    raw=json.dumps(z,allow_nan=False,default=lambda q:q.item())
    return json.dumps(json.loads(raw,object_pairs_hook=unique),sort_keys=True,allow_nan=False).encode()
def populate(cap=None,drop=False):
    a=u['a']
    s=u['six']
    h=u['host'].Host(u['seal']['blob'],u['seal']['pin'],pk,comparison=u['comparison'],actual=a['actual'],roster=u['roster'],
        exposure_bytes=a['E'],exposure_sha=a['pin'],exposure=u['exp'],p7_module=cap or u['p7'],
        same_pass=s['A'],isolation=s['I'],core=s['K'],report=s['G'])
    if drop:
        def broken(**kw):raise ArithmeticError()
        h.s3._hook=broken
    for i,row in enumerate(urows):
        pred={s:l.read_predictions(l.windows[i]) for s,l in u['x'].ls.items()}
        y=np.full((30,2),i/1000.)
        args=(row['key'],pred,y,True)
        if cap:cap.push(h,*args,mask30=np.ones(30,bool))
        else:h.push(*args,mask30=np.ones(30,bool))
        y[:]=np.nan
    return h

def commit(z):return sha(encode(z))
def reject(f):
    try:f()
    except Exception:return
    raise AssertionError('accepted invalid case')
def valid(mem,tmp):
    assert mem.primary==base[0][0] and not h.s3._hook and h.s3.closed
    assert len(mem.metrics)==303 and len(mem.rows)==101
    assert len(mem.records)==303
    results=ret.save(lambda name:(tmp/name).open('x+b'),pk,mem.records,
                     package_sha='a'*64,primary_sha=mem.primary)
    for g,name in enumerate(ret.NAMES):
        path=tmp/name
        b=path.read_bytes()
        q=results[name]
        assert q['status']=='verified' and q['sha256']==sha(b) and q['rows']==303
        # Independent field-level decode. Skip neither empty menus nor abstentions.
        hdr='<8sII32s32s'
        assert struct.unpack_from(hdr,b)==(b'WF7Bv1\0\0',g,303,bytes.fromhex('a'*64),bytes.fromhex(mem.primary))
        pos=struct.calcsize(hdr)
        for rec in mem.records:
            s,i,key,m,rc,sse,ar,why=rec
            assert why is None
            assert struct.unpack_from('<IIIIB',b,pos)==(s,i,len(m),len(rc),0)
            pos+=struct.calcsize('<IIIIB')
            arr=np.asarray(rec[g+3])
            assert np.array_equal(np.frombuffer(b,dtype='<f8',count=arr.size,offset=pos).reshape(arr.shape),arr)
            pos+=8*arr.size
        assert pos==len(b)==q['bytes']
    dup=ret.save(lambda name:(tmp/name).open('x+b'),pk,mem.records,
                 package_sha='a'*64,primary_sha=mem.primary)
    assert all(v['stage']=='open' for v in dup.values())
    def broken(name):
        f=(tmp/(name+'.synthetic')).open('x+b')
        if name==ret.NAMES[1]:
            orig=f.read
            def read(n):
                b=orig(n)
                return b[:-1]+bytes([b[-1]^1]) if n==ret.HEADER.size else b
            f.read=read
        return f
    fault=ret.save(broken,pk,mem.records,package_sha='a'*64,primary_sha=mem.primary)
    assert fault[ret.NAMES[1]]['stage']=='readback' and sum(q['status']=='verified' for q in fault.values())==3
    reject(lambda:ret.save(broken,pk,list(reversed(mem.records)),package_sha='a'*64,primary_sha=mem.primary))
    def test_open(n):return (tmp/(n+'.partial')).open('x+b')
    mix=list(mem.records)
    mix[:2]=mix[1],mix[0]
    reject(lambda:ret.save(test_open,pk,mix,package_sha='a'*64,primary_sha=mem.primary))
    sample=list(mem.records)
    idx=next(i for i,t in enumerate(sample) if len(t[4]))
    rec=sample[idx]
    rc,sse,ar,_=arms.empty(len(rec[4]))
    sample[idx]=(*rec[:3],np.full_like(rec[3],np.nan),rc,sse,ar,'mask')
    missing=ret.save(test_open,pk,sample,package_sha='a'*64,primary_sha=mem.primary)
    assert all(d['status']=='missing' and d['unavailable_cells']>0 for d in missing.values())
    def short(name):
        f=(tmp/(name+'.short')).open('x+b')
        if name==ret.NAMES[2]:
            real=f.write
            f.write=lambda b:real(b[:-1])
        return f
    cut=ret.save(short,pk,mem.records,package_sha='a'*64,primary_sha=mem.primary)
    assert cut[ret.NAMES[2]]['stage']=='write' and sum(q['status']=='verified' for q in cut.values())==3
    print('cross seed mismatch held, masked row four counts verified, short write isolated')
    out=post.outcomes(mem)
    assert all(np.isfinite(a).all() for z in out.values() for m in z.values() for a in m.values())
    print('direct roundtrip 4x303 verified',[q['bytes'] for q in results.values()],'duplicate 4 held, corruption isolated, wrong order held')
    return results

if __name__=='__main__':
    base=choice.complete(populate(),commit,pr,after,u['host'].adapter)
    print('original statuses',base[0][1]['status'],list(base[1]),flush=True)
    assert base[0][1]['status']=='checked' and 'results' in base[1]
    cap=post.Capture(u['p7'])
    h=populate(cap)
    def fail(_):raise ArithmeticError()
    with tempfile.TemporaryDirectory(prefix='WF_SYNTHETIC_') as t:
        orig,out=cap.complete(h,choice=choice,commit=commit,predictions=pr,after_host=after,adapter=u['host'].adapter,
            operations=[('six',lambda m:post.six_values(m,arms)),('example',fail),('write',lambda m:valid(m,Path(t)))])
    print('private fixture status',list(out),out['capture'],out['write'].get('stage'),out['write'].get('reason'))
    assert encode(base)==encode(orig) and not cap.rows and not cap.metrics
    assert not out['capture'] and len(out['write'])==4 and out['example']['reason']=='ArithmeticError'
    print('unchanged primary',base[0][0],'choice+predictions+primary',sha(encode(orig)))
    calls=[]
    cap=post.Capture(u['p7'])
    h=populate(cap,True)
    assert h.s3.failed_at and not cap.errors
    orig,out=cap.complete(h,choice=choice,commit=commit,predictions=pr,after_host=after,adapter=u['host'].adapter,
            operations=[('six',lambda m:post.six_values(m,arms))])
    assert out['six']=={s:dict(windows=101,actions=10952,replacements=7750,missing=0,nonfinite=0) for s in pk}
    cap=post.Capture(u['p7'])
    h=populate(cap)
    reject(lambda:cap.complete(h,choice=choice,commit=lambda z:None,predictions=pr,after_host=after,
            adapter=u['host'].adapter,operations=[('no',calls.append)]))
    assert not calls and not cap.rows and not cap.metrics
    print('PASS original S3 failure isolated, primary failure blocks supplement, no real reader or custody service')
