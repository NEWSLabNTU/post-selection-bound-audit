import pathlib,json,hashlib,collections
P=pathlib.Path
z=P(__file__).resolve().parent
l=z.parents[3]/'cl131_post_seed2_tools/phase_b/ssh_log/9044_10.4.42.241'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
e=json.loads((z/'expected.json').read_bytes())
m=json.loads((l/'meta.json').read_bytes())
assert m['rc']==0 and h(z/'readonly.sh')==m['request_sha256'] and h(l/'stdout.txt')==m['stdout_sha256']
raw=(l/'stdout.txt').read_text().splitlines()
exe,real=raw[0].split()
host,*body,end=[json.loads(r) for r in raw[1:]]
assert end==['complete'] and host[1]=='newslab-server-241'
ps=[r[1:] for r in body if r[0]=='package']
project={r[1]:r[2] for r in body if r[0]=='project'}
assert set(project)=={p for p,(_,_,k) in e['rows'].items() if k=='project'}
src=str(z.parent/'fit241/sign.json')
rows=[]
def add(role,source,path,expected,actual,ok=True):
 state='MISSING' if actual=='MISSING' else 'DEFERRED' if role=='deferred' else 'UNPINNED' if expected is None else 'MATCH' if expected==actual and ok else 'CONFLICT'
 rows.append(dict(role=role,source=source,target=path,expected=expected,actual=actual,state=state,post=None))
for p,(ref,expected,kind) in e['rows'].items():
 add(kind,ref,p,expected,exe if kind=='interpreter' else project.get(p),kind!='interpreter' or host[3:]==e['python'][:2])
assert len(ps)==len(set(p[1] for p in ps))
for name,version,digest in e['packages']:
 found=[p for p in ps if p[1]==name]
 if not found:
  add('RECORD',src,name,digest,'MISSING')
  continue
 p,n,v,vh,mp,mh=found[0]
 add('RECORD',src,p+'/RECORD',digest,vh,v==version)
 rows[-1].update(expected_name_version=[name,version],actual_name_version=[n,v])
 add('metadata',src,mp,None,mh)
for p,n,v,vh,mp,mh in ps:
 if n not in {x[0] for x in e['packages']}:add('extra',src,p+'/RECORD',None,vh)
ordered=[p[1:4] for p in ps]==e['packages']
assert len(project)==49
count=collections.Counter(r['state'] for r in rows)
out=dict(CL=1229,host=host,reviewer='Wayformer executor',role='B production preplacement only',expected_sha256=h(z/'expected.json'),expected_path=str(z/'expected.json'),stdout_sha256=h(l/'stdout.txt'),receipt=str(l/'meta.json'),receipt_sha256=h(l/'meta.json'),interpreter_resolved=real,ordered_packages_equal=ordered,ordered_manifest_expected=e['manifest'],ordered_manifest_observed=None,rows=rows,total=len(rows),counts=count,admit=False)
print(count,len(rows),ordered,collections.Counter(project.values()))
with (z/'inventory.json').open('x') as f:json.dump(out,f,indent=1)
assert ordered and exe==e['python'][2] and host[3:]==e['python'][:2] and not count['CONFLICT']
