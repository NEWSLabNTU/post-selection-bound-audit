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
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "8277": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md",
  "9ea34013d067bc965d869410a2b979319653b461bc471524d47a8b84c97c6dd7"
 ],
 "8278": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_A04_29Q7.txt",
  "8608eee1d7284f83538d9e1738a4bfe1e4eaf67ca5d306d79d10e0ae8913ebff"
 ],
 "8281": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_NEXT_29Q7.md",
  "9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41"
 ],
 "8282": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_NEXT_29Q7.txt",
  "cccb9a09dfe81d22c6432de0bebb1e795ddc8662a443af06ab4a6743c76aa658"
 ],
 "8283": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A24_29M.md",
  "2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27"
 ],
 "8284": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A24_29M.txt",
  "48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4"
 ],
 "8285": [
  "cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q8.tsv",
  "c25c3b6e7e03df20e8e85a5a2bde90356fa680f32f3c0c34a2f99ed071441d7d"
 ],
 "8524": [
  "cl1329_keyan11/range_a04_28h/route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "8530": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py",
  "120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1"
 ],
 "8531": [
  "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
  "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
 ],
 "8532": [
  "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
  "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
 ],
 "8548": [
  "cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py",
  "fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298"
 ],
 "8706": [
  "cl1329_keyan11/aux_29l_site/site_nd_v2.py",
  "2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0"
 ],
 "8888": [
  "cl1329_keyan11/direct_30e/records/a04_held_e.tsv",
  "b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca"
 ],
 "8896": [
  "cl1329_keyan11/direct_30e/HANDOFF_E.md",
  "162a05b09d2e749209da34912a685097b6d5a418ca00804fcb9cf46831065a44"
 ],
 "8897": [
  "cl1329_keyan11/direct_30e/CLAIMS_HANDOFF_E.txt",
  "b5e1ec3d1893b5cba281c6cf86767bf31618d81619944ac4169cf6b852fb1dbe"
 ],
 "9000": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md",
  "5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2"
 ],
 "9001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt",
  "2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
def clean(s):
    return re.sub(r'(?i)\b[a-f0-9]{24,}\b|(?:[A-Za-z]:[\\/]|/(?:home|mnt|root|opt|srv|var|tmp|scratch|data)/)\S+|(?:[a-z0-9_.\-]+[\\/]){3,}[\w./\\\-]+','<held>',s)
def cites(doc):
    return {int(v[0][1:]):[v[2].replace(chr(92),'/').removeprefix('T5/'),v[3]] for l in doc if ' | sha | ' in l and l.startswith('C') for v in [l.split(' | ')]}
def install(i,pair):
    ref[str(i)]=pair
    print('bind',i,pair[0],pair[1])
def desc(i,doc,show=lambda s:True):
    for n,l in enumerate(doc,1):
        if l.startswith(chr(96)*3+'claims'):break
        if l and show(l):print('note',i,n,clean(l))
    print('pointers',i,[(k,Path(p).name) for k,(p,h) in cites(doc).items() if p.endswith(('.md','.py','.tsv','.sh','.ps1'))])

def local(i,p):
    ck('named '+p.name,p.is_file(),True)
    install(i,[p.relative_to(T).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()])
def line(i,n,l):print('line',i,n,clean(l)[:390])
def view(i,pattern='',start=1,stop=5000):
    for n,l in enumerate(raw(i),1):
        if n>=start and n<=stop and l.strip() and re.search(pattern,l):line(i,n,l)

a=cites(verified(9000,9001))
for k,j in ((8413,8896),(8414,8897),(8438,8888),(8281,8281),(8282,8282),(8283,8283),(8284,8284),(8285,8285),(8277,8277),(8278,8278)):
    ck('dispatch '+str(k),a[k]==ref[str(j)],True)
for k in (8381,8382,7014,7015): print('reference only',k,Path(a[k][0]).name)
for k in (8446,8447,8448,8449):install(k+560,a[k])
for i in (9006,9008,8281,8283,8531):
    desc(i,verified(i,i+1),lambda s:bool(re.search(r'A04|A32|A25|A26|A27|三格|独立|复用|截止|一、|二、|三、|四、|批准|权限|对象|速度|历史|旧表|同批|可换',s)))
for n,l in enumerate(raw(8285),1):
    if n==1 or l.split('\t')[0] in ('A04','A32','A25','A26','A27','A03','A05','A09','A10','A11'):print('queue',n,clean(l))
for i in (8524,8530,8548,8706):
    view(i,r'^(def |class |from |import |[A-Z_]+ *=)|A32|table1|h_missing|summary|receipt|authorization|retain|fields|choose\(')
K=T/'cl1329_keyan11'
print('task administrative folders',sorted(p.name for p in K.iterdir() if p.is_dir() and re.search('aux_29|four_tables_28g|range_a04|aux_30',p.name)))
for name in ('aux_29l','aux_29l_site','aux_29m','aux_29l_receive','aux_29m_receive','four_tables_28g','four_tables_28g_print','range_a04_28h'):
    here=K/name
    if not here.is_dir():continue
    print('existing',name,sorted(p.name for p in here.iterdir() if p.suffix in ('.py','.md','.tsv') or p.is_dir()))
    if (here/'records').is_dir():print('admin only',name,sorted(p.name for p in (here/'records').iterdir() if re.match(r'(?i)(?:admin|hand|claims_hand|ack|accept|receipt|review|verified|final)',p.name)))
print('RESULT: PASS')
