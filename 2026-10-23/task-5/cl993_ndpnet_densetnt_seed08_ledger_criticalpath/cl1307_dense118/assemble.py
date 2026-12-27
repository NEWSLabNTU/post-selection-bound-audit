"""Local only. Copy pinned code and construct the two disjoint code manifests. Never reads study files."""
from pathlib import Path
import hashlib, json, re, sys
here=Path(__file__).resolve().parent
base=here.parent
t5=base.parent
q=t5/'cl1307_keyan10'
pkg=here/sys.argv[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes()
    if sha(b)!=h:raise ValueError(str(p))
    return b
def put(path,b):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('xb') as f:f.write(b)
request=pin(q/'REQUEST_NEXT_CL1307_r2.md','ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec')
pins={int(i):(t5/p,h) for i,p,h in re.findall(r'C(\d+) \| sha \| T5\\([^\n|]+?) \| ([0-9a-f]{64})',request.decode())}
for n in (6,*range(17,33)):pin(*pins[n])
for n in (17,19,20,22,23,28,29,30,32):
    p,h=pins[n]
    name=Path('cl1306_keyan10/dense')/p.name if n in (20,22,23,32) else Path(p.name)
    buf=pin(p,h)
    if n==20:
        # Observer calls only. Do not change DD01, the inputs, math or output format.
        for marker,call in [(b"    ok(site.live_environment('after_load'",b"    site.observe_load(path,model)"),
                            (b"        ok(xy.shape==",b"        site.observe_call(model,item,xy,p)"),
                            (b"        initial=path.digest(ctx)",b"        site.observe_anchor(ctx,r)")]:
            assert buf.count(marker)==1
            buf=buf.replace(marker,call+b'\n'+marker)
    put(pkg/name,buf)
for name in ('registered_pool.py','scenario_descriptor_set.pb','shared_actions.py','womd_roster.py'):
    p=pins[21][0].parent/name
    buf=p.read_bytes()
    assert sha(buf)+'  entry/'+name in (base/'n0_entry/records/cl1147_read118_01.txt').read_text(encoding='utf8')
    put(pkg/'entry'/name,buf)
survey=(base/'n0_entry/records/cl1148_survey118_06.txt').read_text(encoding='utf8')
evidence=(base/'n0_entry/records/cl1147_read118_01.txt').read_text(encoding='utf8')
sources={p:h for h,p in re.findall(r'([0-9a-f]{64})  /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/(densetnt/formal/\S+)',survey)}
assert len(sources)==10 and all(h+'  sources/'+p in evidence for p,h in sources.items())
put(pkg/'sources.json',json.dumps(sources,sort_keys=True,indent=2).encode())
# Keep CL1148's nearer-end interpolation and exact cuts and values in the independent implementation.
s=pin(*pins[31]).decode()
old='q.append(v[l]+(a-l)*(v[l+1]-v[l]))'
assert s.count(old)==1
s=s.replace(old,'''t=a-l
        x0,x1=v[l],v[l+1]
        q.append(x0+(x1-x0)*t if t<0.5 else x1-(x1-x0)*(1-t))''')
s=s.replace('    lab=np.array','    need(np.asarray(q).tobytes()==table.cuts.tobytes())\n    lab=np.array')
s=s.replace('    return sealed.compare','        need(ref.tobytes()==table.values[i].tobytes())\n    return sealed.compare')
put(pkg/'independent.py',s.encode())
for domain in ('B1','B2'):
    files={}
    for p in sorted(pkg.rglob('*')):
        if not p.is_file() or p.name.startswith('MANIFEST'):continue
        if domain=='B1' and p.name in ('training.py','build_table.py','dense_input.py','ctrain_lib.py','independent.py'):continue
        buf=p.read_bytes()
        if p.suffix=='.py':compile(buf,str(p),'exec')
        files[p.relative_to(pkg).as_posix()]=sha(buf)
    b=json.dumps(files,sort_keys=True,indent=2).encode()
    put(pkg/('MANIFEST.'+domain),b)
    print(domain,len(files),sha(b))
