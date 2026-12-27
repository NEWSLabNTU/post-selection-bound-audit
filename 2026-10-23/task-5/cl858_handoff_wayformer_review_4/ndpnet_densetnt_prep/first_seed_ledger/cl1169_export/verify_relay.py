from pathlib import Path
import sys,json,re,hashlib,shutil,os
import relay as a
o=a.o
r=a.r
s,rx,tag=sys.argv[1:]
assert s in ['06','07','08'] and re.fullmatch('[a-zA-Z0-9_]+',rx) and re.fullmatch('[a-zA-Z0-9_]+',tag)
def sha(p):return a.c.sha(p)
name='ndpnet_202610'+s+'.bin'
obj,=[x for x in a.spec if x['file']==name]
receipt=r/(name+'.verified.json')
check=json.loads(receipt.read_bytes())
assert check==dict(name=name,bytes=obj['bytes'],sha256=obj['sha256'])
text=(o/'records'/(rx+'.txt')).read_text('utf-8-sig')
assert re.search(r'\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0',text)
proofs=[json.loads(line[8:]) for line in text.splitlines() if line.startswith('FILE_OK ')]
for f,n,h in a.entries([obj]):
    proof,=[p for p in proofs if p['file']==f]
    assert proof['bytes']==n and proof['expected']==proof['observed']==h
    print('241 observed',proof['file'],proof['observed'],'expected',h)
print('D BEFORE',shutil.disk_usage(r).free)
seen=set()
files=[]
calls=[json.loads(z) for z in (r/'calls.jsonl').read_text().splitlines()]
def add(p,kind,expected):
    assert not p.is_symlink() and p.is_file() and p.resolve()==p and str(p) not in seen
    seen.add(str(p))
    h=sha(p)
    assert h==expected
    files.append(dict(kind=kind,path=str(p),size=p.stat().st_size,sha=h))
def meta(x,host):
    assert x['host']=='10.4.42.'+host
    folder=a.logs/('%04d_%s'%(x['n'],x['host']))
    j=json.loads((folder/'meta.json').read_bytes())
    assert all(x[k]==v for k,v in j.items())
    return folder
whole=hashlib.sha256()
parts=[]
for i in range((obj['bytes']+a.B-1)//a.B):
    ident=name+'.'+str(i)
    rec=json.loads((r/(ident+'.json')).read_bytes())
    assert rec['name']==name and rec['part']==i
    wire=r/(ident+'.wire')
    d=meta(rec['down'],'243')
    u=meta(rec['up'],'241')
    rootout=d/'stdout.txt'
    assert wire.samefile(rootout)
    assert rec['wire_sha256']==rec['up']['request_sha256']==rec['down']['stdout_sha256']
    assert (u/'stdout.txt').read_text().split()[:4]==['ACCEPT',ident,str(rec['length']),rec['sha256']]
    buf,h,hz=a.validate(wire,ident,min(a.B,obj['bytes']-i*a.B))
    assert rec['sha256']==h and rec['compressed_sha256']==hz
    whole.update(buf)
    add(wire,'wire',rec['wire_sha256'])
    add(rootout,'stdout',rec['wire_sha256'])
    crlf_hash=a.c.H(wire.read_bytes().replace(b'\n',b'\r\n'))
    outgoing=[x for x in calls if x['script']==ident+'.wire']
    assert any(x['n']==rec['up']['n'] for x in outgoing)
    for x in outgoing:
        folder=meta(x,'241')
        assert x['request_sha256']==rec['wire_sha256']
        add(folder/'request.txt','request',crlf_hash)
    parts.append(dict(part=i,ident=ident,raw_sha256=h,compressed_sha256=hz,wire_sha256=rec['wire_sha256'],up_request_disk_sha256=crlf_hash,source=rec['down']['n'],dest=rec['up']['n'],length=len(buf)))
    if i%20==0:print('verified',i,flush=True)
assert whole.hexdigest()==obj['sha256']
print('PC observed',whole.hexdigest(),'expected',obj['sha256'])
result=dict(seed=s,name=name,size=obj['bytes'],sha256=whole.hexdigest(),source_manifest=obj['manifest_sha256'],remote_evidence=rx,remote_evidence_sha256=sha(o/'records'/(rx+'.txt')),parts=parts,items=files,transport_command=a.prefix.decode(),encoded_frame_spec='prefix (LF) followed by #ident raw_sha256 packed_sha256 escaped_base64 LF. SSH incoming request.txt uses CRLF. Frame bytes retained on 243 under parts/.')
out=o/'records'/('cleanup_'+s+'_'+tag+'.json')
with out.open('x') as f:json.dump(result,f,indent=1)
print('Verified bulk PC paths',len(files),'reclaim estimate',sum(x['size'] for x in files if x['kind']!='wire'),'manifest',sha(out))
