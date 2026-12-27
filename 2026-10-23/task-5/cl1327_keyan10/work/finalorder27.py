from base27 import *
import time,base64
fullcheck(J)
F=F/'r3'
assert h(F/'REVIEW.sha256')=='bef2f8e9b7b4170f5a58df9f0b2d454ba8a8e45377fd328ce2fec2b696f1dcd9'
for l in t(F/'REVIEW.sha256').splitlines():
 k,f=l.split('  ');assert h(T/f)==k
note=t(Z/'mt3.txt');assert 'PASS' in note and h(O/'registrar_r3.py') in note and h(O/'launch_r3.template') in note
lp=h(F/'LAYOUT.json')
assert lp=='b300ee98766fd336c94d2c76bf71330e62f71759e6dc982ddf8b60defe6aab55' and lp in t(Z/'wf3.txt')
cold=ast.literal_eval(t(F/'COLD27.sh').split('RAW = ',1)[1].splitlines()[0])
z=zipfile.ZipFile(F/'WF27.zip')
q=json.loads(t(F/'LAYOUT.json'))
assert len(q)==10 and set(q)|{'LAYOUT.json'}==set(z.namelist())==set(cold)
for name,(digest,hexdata) in cold.items():
 assert bytes.fromhex(hexdata)==z.read(name)==(F/name).read_bytes()
 assert digest==q.get(name,lp)==h(F/name)
for name in ['contract26.py','WF_O_ENTRY.zip','FILES.json']:assert q[name]==pins[name]
assert q['registrar.py']==h(O/'registrar_r3.py')
for i in (9754,9755,9756,9757,9758):authenticated(i)
print('verified 33,10,11,19')
if len(sys.argv)<2:sys.exit()
cold_id=int(sys.argv[1])
rec27=authenticated(cold_id)
assert b'WF27 COLD_CODE_ONLY /home/thsxw/WF_COORD27R 11 ' in rec27
for k,(v,b) in cold.items():assert f'{k} {len(bytes.fromhex(b))} {v}'.encode() in rec27
rv=(Z/'rv.txt').read_bytes()
assert b'PASS' in rv and (lp.encode() in rv or h(F/'REVIEW.sha256').encode() in rv)
prior=json.loads(t(C/'event26.json'))
assert h(C/'event26.json')=='24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c'
ev=prior
d=ev['decision']
start=time.time_ns()-60*10**9
until=int(datetime.datetime.fromisoformat('2026-12-19T14:00:00+08:00').timestamp())*10**9
assert 14400*10**9<until-start<=86400*10**9
ev['layout']=d['layout']=lp
d.update(from_ns=start,until_ns=until)
d['seconds']['gap']=(until-start)//10**9
orig={k:base64.b64decode(v) for k,v in ev['originals'].items()}
assert d['proofs']=={k:sha(v) for k,v in orig.items()}
def upd(key,**kw):orig[key]=wire(dict(json.loads(orig[key]),**kw))
upd('slot',from_ns=start,until_ns=until,proof=h(log(9754)),scheduler='Passive until verified predecessor death before REGISTRAR25. One original WF-O registration only. MTR 06 retained. No PC signing path. No HP while unresolved.')
upd('order',basis=h(J),gpu06=h(log(9758)),hp07=h(log(9757)),concurrency=h(log(9755)),expires=until,predecessor=h(C/'event26.json'))
upd('peaks',seconds=d['seconds'],audit=h(Z/'rv.txt'),measurements=[h(log(i)) for i in (9754,9755,9757,9758)])
upd('custody',extension=h(J),gate=h(JV),proof=h(log(9754)),last_order=h(C/'event26.json'),prior_layout=layout)
upd('isolation',launch=h(O/'launch_r3.template'),layout=lp,site=h(log(cold_id)),check=h(F/'changes.diff'))
upd('restricted_output',operator=h(F/'bridge26.py'))
orig.update(code=(F/'REVIEW.sha256').read_bytes(),review=rv,operator=(Z/'wf3.txt').read_bytes(),independent=(Z/'mt3.txt').read_bytes(),site=authenticated(9754))
d['proofs']={k:sha(v) for k,v in orig.items()}
assert len(orig)==14 and h(G)==d['owner']==d['proofs']['shared'] and h(V)==d['claims']
ev['originals']={k:base64.b64encode(v).decode() for k,v in orig.items()}
dh=sha(wire(d))
ev['anchor'].update(decision=dh,slot=d['proofs']['slot'],order=d['proofs']['order'])
ev['allocation'].update(anchor=sha(wire(ev['anchor'])),decision=dh,start=start,until=until,site=d['proofs']['site'],slot=d['proofs']['slot'])
data=wire(ev)
sh=t(O/'launch_r3.template').replace('@ORDER@',sha(data)).replace('@LAYOUT@',lp).replace('@EVENT@',base64.b64encode(data).decode())
ast.parse(sh.split("<<'ONLY'\n")[1].split('\nONLY')[0])
put(O/'event26.json',data)
put(O/'launch.sh',sh)
print('order',sha(data),'decision',dh,'launch',h(O/'launch.sh'),'limit',datetime.datetime.fromtimestamp(until/1e9))
