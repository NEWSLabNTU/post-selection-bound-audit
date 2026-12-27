from provisionC import *
import base64,time
cold=int(sys.argv[1])
record=authenticated(cold).decode().splitlines()
assert any("WF26 COLD_CODE_ONLY /home/thsxw/WF_COORD26C 11 " in x for x in record)
for k,v in raw.items():
 assert f'{k} {len(bytes.fromhex(v[1]))} {v[0]}' in record
op=const['OP'];coord=const['COORD']; boot=json.loads(t(A/'cold24/prepared_9691.json'))['site']['runtime']['boot']
assert boot=='a11acd87-d3ec-4314-b818-3d5377592b66'
review=(X/'rvC.txt').read_bytes()
assert b'PASS' in review and (layout.encode() in review or h(W/'REVIEW.sha256').encode() in review)
assert b'PASS' in (X/'mtC.txt').read_bytes() and pins['bridge26.py'] in t(X/'mtC.txt')
assert layout in t(X/'wfC.txt')
assert h(C/'launch.template')=='e5a40ce88215e21277b8681a752f4fa4022f65f45e92b90cba375dda8b2b2bf7'
start=time.time_ns()-60*10**9
until=start+36000*10**9
assert datetime.datetime.fromtimestamp(until*1e-9)<datetime.datetime(2026,12,19,2)
gi=2**30
budget=dict(memory=24*gi,other_ram=0,reserve=4*gi,disk=10*gi,other_disk=16*gi,inodes=18000,other_inodes=18000,fd=256,seconds=14400)
vram=dict(wf_mib=8192,growth_mib=4096,reserve_mib=2048)
seconds=dict(load=2100,forward=3300,readback=4200,io=3600,handover=1200,gap=36000)
assert sum(seconds.values())-seconds['gap']==budget['seconds']
orig=dict(review=review,pc_off=(P/'PC_OFF_241.txt').read_bytes(),shared=G.read_bytes(),
 slot=wire(dict(issuer=coord,run=const['RUN'],gpu=const['GPU'],from_ns=start,until_ns=until,
   scheduler='241 only, exclusive original O issuer in registered WFO1307a01. Existing 06 continues, co-residency allowed. No HP07 before explicit settlement. No duplicate or PC release.',registration=const['REG'],ready=const['READY'],boot=boot,proof=h(log(9736)))),
 order=wire(dict(authority=coord,owner=h(G),plan='4 h after O admission in the eligible interval. Wait on server before any claim. Earlier of return or expiry ends lease. No automatic reissue. Retain unresolved commitment on failure. No HP before original 06 admission, actual vacancy and K6 release.',
   basis=h(X/'mt26.txt'),gpu06=h(log(9739)),hp07=h(X/'hostC.txt'),concurrency=h(log(9748)),expires=until)),
 peaks=wire(dict(budget=budget,vram=vram,seconds=seconds,origin=h(g(1)),cost='planning with margin, not observed peak',reserve='24 GiB WF within existing K6 allocation, 4 GiB other growth; K6 additionally charged at actual unspent increment on every check by registrar and bridge, not a second fixed sum',audit=h(X/'review26.txt'),measurements=[h(log(i)) for i in (9736,9737,9738,9739,9748)])),
 custody=wire(dict(op=op,coord=coord,authority=h(g(6)),request=h(g(7)),registration=h(log(9705)),unissued_before=[h(log(i)) for i in (9740,9741,9742,9743,9744,9745,9746,9747)],first_coordinator=h(Y/"coord/event26.json"),proof=h(log(9736)),scope='registered a01 only. Preserve legacy registration and lock, no old IPC send.')),
 runtime=(A/'cold24/prepared_9691.json').read_bytes(),operator=(X/'wfC.txt').read_bytes(),
 isolation=wire(dict(scope='Original private 241 user and sealed parent. Six serial processes, one interpreter per role and seed. Keep 0700/0600, no label or downstream access.',launch=h(C/'launch.template'),layout=layout,site=h(log(cold)),check=h(origW/'entry.diff'))),
 code=(W/'REVIEW.sha256').read_bytes(),independent=(X/'mtC.txt').read_bytes(),
 restricted_output=wire(dict(release=False,scope='Administrative receipt, counts, timings, peaks and unlabelled same-input O and F aggregate comparisons only. No payload.',order=h(G),operator=h(W/'bridge26.py'),reader=pins['receipts.py'])),
 site=authenticated(9736))
approved='private limits operator runtime unused code independent restricted_output site shared sole_issuer no_hp_delay mtr_science_preserved'.split()
# Authenticated conditional coordinator decision. Issuer must independently recheck the active site before registration.
proofs={k:sha(v) for k,v in orig.items()}
decision=dict(from_ns=start,until_ns=until,seconds=seconds,budget=budget,vram=vram,accepted=dict.fromkeys(approved,True),
    decision='APPROVED_ONCE',priority='SHARED_O',issuer='server-241',op=op,registrar=coord,host='newslab-server-241',gpu=const['GPU'],run=const['RUN'],owner=h(G),claims=h(V),registration=const['REG'],ready=const['READY'],prepared=const['PREP'],manifest=const['MAN'],layout=layout,entry=pins['FILES.json'],pc_disabled=True,downstream_release=False,proofs=proofs)
dh=sha(wire(decision))
anchor=dict(authority=coord,run=const['RUN'],registration=const['REG'],ready=const['READY'],decision=dh,shared=h(G),slot=proofs['slot'],order=proofs['order'])
allocation=dict(authority=coord,boot=boot,owner=h(G),run=const['RUN'],anchor=sha(wire(anchor)),decision=dh,start=start,until=until,site=proofs['site'],slot=proofs['slot'])
raw_order=wire(dict(layout=layout,anchor=anchor,decision=decision,originals={k:base64.b64encode(v).decode() for k,v in orig.items()},allocation=allocation))
script=t(C/'launch.template').replace('@ORDER@',sha(raw_order)).replace('@LAYOUT@',layout).replace('@EVENT@',base64.b64encode(raw_order).decode())
ast.parse(script.split("<<'ONLY'\n")[1].split('\nONLY')[0])
put(C/'event26.json',raw_order)
put(C/'launch.sh',script)
print('order',sha(raw_order),'decision',dh,'launch',h(C/'launch.sh'),datetime.datetime.fromtimestamp(until/1e9))
