from pathlib import Path
import sys,subprocess,json
import copier as c
here=Path(__file__).resolve().parent
test=here/sys.argv[1]
dst=test/'dst'
src=test/'src'
if len(sys.argv)>2:
    c.shutil.disk_usage=lambda path:type('Usage',(),{'free':c.LIMIT})
    data=src/'06.bin'
    c.copy_one(data,dst,data.name,data.stat().st_size,c.sha(data),stop_after=1)
    raise SystemExit(2)
def fail(tag,fn,expected):
    try:fn()
    except ValueError as exc:
        print(tag,'observed',str(exc),'expected',expected)
        assert expected in str(exc)
    else:raise RuntimeError('unexpected acceptance '+tag)
for limit,key in [(c.LIMIT,'X-2'),(c.PC_LIMIT,'X-6')]:
    c.gate(limit,limit)
    print(key,'observed accept',limit,'expected pass')
    fail(key,lambda:c.gate(limit-1,limit),'DISK_STOP')
test.mkdir()
src.mkdir()
dst.mkdir()
(dst/'.cl1169').mkdir()
assert c.shutil.disk_usage(here).free>=60000000000
c.shutil.disk_usage=lambda path:type('Usage',(),{'free':c.LIMIT})
spec=[]
for k in ['06','07','08']:
    body=k+'.bin'
    manifest=k+'.json'
    data=k.encode()*((5*1024*1024) if k=='06' else 30)
    (src/body).write_bytes(data)
    (src/manifest).write_bytes(k.encode())
    spec.append(dict(seed=int('202610'+k),file=body,bytes=len(data),sha256=c.H(data),manifest=manifest,manifest_bytes=2,manifest_sha256=c.H(k.encode())))
p=subprocess.run([sys.executable,'-B',__file__,sys.argv[1],'interrupt'])
print('X-4 interruption observed',p.returncode,'expected 17')
assert p.returncode==17 and not (dst/'06.bin').exists() and (dst/'.cl1169/06.bin.partial').stat().st_size==8388608
for name,n,h in c.files(spec):
    if name=='08.bin':
        fail('X-5',lambda:c.land(dst,spec),'UNVERIFIED')
        assert not (dst/'LANDED_CL1169.json').exists()
    c.copy_one(src/name,dst,name,n,h)
    assert c.sha(dst/name)==h
    print('X-1 X-3 X-4 identical existing observed',c.existing(dst/name,n,h),'expected True')
print('X-5 positive',c.land(dst,spec))
different=test/'modified.bin'
b=bytearray((dst/'08.bin').read_bytes())
b[0]^=1
different.write_bytes(b)
fail('X-1',lambda:c.receipt(dst,different,len(b),spec[-1]['sha256'],c.LIMIT,0,0,'test'),'DEST_SHA_STOP')
for k in ('relay','destination'):
    alt=test/k
    alt.mkdir()
    (alt/'08.bin').write_bytes(b)
    fail('X-3 '+k,lambda:c.copy_one(src/'08.bin',alt,'08.bin',len(b),spec[-1]['sha256']),'CONFLICT')
    assert (alt/'08.bin').read_bytes()==b
print('X-7 fixture retained',all(c.sha(src/name)==h for name,n,h in c.files(spec)))
print('RESULT: PASS')
