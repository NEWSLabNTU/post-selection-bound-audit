from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3700": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "3701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "3739": [
  "cl1329_keyan11/aux_29l_site/site_nd.py",
  "cdea23a3874f09a256c5a354699335b8494ac876f2476198db22b5a704b5435a"
 ],
 "3743": [
  "cl1329_keyan11/aux_29l_site/request_nd_site.sh",
  "1099eeb2a46ed19b51f4a2be69f2c73707a52a352c5ca33bc078c3c836c4ba1c"
 ],
 "3744": [
  "cl1329_keyan11/aux_29l_site/receive_nd_site.py",
  "b857cb61fb982e614cae51d8aa713b09c784362484fa5251f667116538c2d193"
 ],
 "3751": [
  "cl1329_keyan11/aux_29l_site/records/verify_site.txt",
  "95f2317d7313c9f64770a62be2cbddc8145d2ad46ba38403eb60bb3b111c6fb3"
 ],
 "3753": [
  "cl1329_keyan11/aux_29l_site/records/cold_nd.txt",
  "3d42b6e0f5106224d59d622dd4d86f759f984879e13614834f6cf6477a39a91d"
 ],
 "3754": [
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 "3755": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,difflib
pair(T/ref['3700'][0],ref['3700'][1],ref['3701'][1])
for i in ref:raw(i)
def b(i):return (T/ref[str(i)][0]).read_bytes()
def sha(x):return hashlib.sha256(x).hexdigest()
def put(name,data):
    with (D/name).open('xb') as f:ck('size '+name,f.write(data),len(data))
    ck('readback '+name,(D/name).read_bytes()==data,True)
    print('artifact',name,sha(data))
def part(i,key):
    src=b(i).decode()
    value,=[n for n in ast.parse(src).body if getattr(n,'name',None)==key]
    return ast.get_source_segment(src,value)
for k in ('Local','old_inputs','process','execute','skip'):
    ck('same '+k,part(3739,k)==part(3755,k),True)
for term in ('S_action','oid(','action_ade','top1','Frame.measured('):
    ck('absent '+term,term.encode() in b(3755),False)
for i in (3754,3755):ast.parse(b(i))
head,rest=b(3743).split(b"<<'END_29L_ND'\n")
body,tail=rest.split(b'END_29L_ND\n')
ck('first worker',sha(body),'a17c08aeda8097071c4995efd4dd81a4253f45a583b54fe8e1716b2e634d3f1f')
top,remain=body.split(b'\n',1)
modules=ast.literal_eval(top.decode()[8:])
ck('old last',modules.pop()==('site_nd',b(3739),sha(b(3739))),True)
ck('retained',len(modules),10)
for name,i in [('axis_nd',3754),('site_nd_v2',3755)]:modules.append((name,b(i),sha(b(i))))
worker=b'modules='+ascii(modules).encode()+b'\n'+remain
ast.parse(worker)
ck('one worker pin',tail.count(sha(body).encode()),1)
request=head+b"<<'END_29L_ND'\n"+worker+b'END_29L_ND\n'+tail.replace(sha(body).encode(),sha(worker).encode())
ck('sole marker',request.splitlines().count(b'END_29L_ND'),1)
rc=b(3744)
ck('receiver old pin',rc.count(sha(b(3743)).encode()),1)
ck('receiver old filename',rc.count(b'request_nd_site.sh'),1)
receiver=rc.replace(sha(b(3743)).encode(),sha(request).encode()).replace(b'request_nd_site.sh',b'request_nd_v2.sh')
ast.parse(receiver)
put('records/site_v2.diff',(''.join(difflib.unified_diff(b(3739).decode().splitlines(True),b(3755).decode().splitlines(True),fromfile='site_nd.py',tofile='site_nd_v2.py'))).encode())
put('request_nd_v2.sh',request)
put('receive_nd_v2.py',receiver)
print('worker SHA256',sha(worker))
for i in ref:raw(i)
print('RESULT: PASS')
