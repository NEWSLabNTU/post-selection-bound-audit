from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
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
 "7822": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/HANDOFF_WF_Q5.md",
  "54662feae678def5e7a2fdf465eebceae7759a495eb97c227588482d37f1fead"
 ],
 "7823": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/CLAIMS_HANDOFF_WF_Q5.txt",
  "6025d409997f06a9c678e0c8bfe4b1bcbb971d46f37b82a0c3ee656be23f91e1"
 ],
 "8703": [
  "cl1328_wf_origin/aux_29l_envelope/step_p/step_q/join_wf_q.py",
  "db24cfe3cca1bb0c1e5f49a95d6988fe9b92150220e76a4601c446fe3486afe6"
 ],
 "8704": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/wf_cells_q5.py",
  "9987e811c5689eacb412a8019cc63685cbf48626b85cabc1909611e78daf6f43"
 ],
 "8705": [
  "cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/LOCK_Q5.tsv",
  "6a1375b9db383c4c80842f787835dbf39859e7281547de04a8d019606dd80fc0"
 ],
 "9028": [
  "cl1329_keyan11/four_tables_28g/job_g_wf.py",
  "7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c"
 ],
 "9042": [
  "cl1328_wf_origin/aux_29l_envelope/site_wf01.py",
  "1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303"
 ],
 "9203": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "9217": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "9218": [
  "cl1328_wf_origin/aux_29l/site_only/HANDOFF_WF_SITE_29L.md",
  "35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583"
 ],
 "9231": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "9233": [
  "cl1328_wf_origin/aux_29l/site_only/CLAIMS_HANDOFF_WF_SITE_29L.txt",
  "91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3"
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

# Only the existing ordinary software excerpts filed in the WF handoff.
# No imports, installation, archive, ledger, business, or console data.
import ast
f=cites(verified(7822,7823))
s=cites(verified(9218,9233))
ck('same writer text Q5 and 29L',s[5311]==f[5311],True)
for i,k,name,patt in [
    (9245,5311,'writer_l.txt',r'^(?:reduced|output|item7|readers39/(?:native|item7)|intake) \d+ .*?(?:\brows\b|b7|J\b|top1|\bmode\b|reduced|REDUCED|\.shape|^def |arms|header|digest)'),
    (9246,5314,'trace_l.txt',r'^[\w/.]+\.py \d+ .*?(?:\brows\b|REDUCED|reduced\.|\bb7\b|\.J\b|item7|files\[|\.top1\b)'),
    (9247,5317,'pointer_l.txt',r'^(?:supervisor|readers39/(?:dual|native|main)|operator_main) \d+ .*?(?:seed|role|files|REDUCED|reduced|commit|\.gate|\.item4|header|\.sha|\.b7|\.rows|draw)')]:
    pair=s[k]
    ck('existing software listing '+str(k),Path(pair[0]).name,name)
    install(i,pair)
    view(i,patt)
view(9203,r'class Action|kind:|slot:|candidate:',1,48)
view(9231,'',196,237)
view(9217,'',714,739)
view(9042,'',108,143)
view(9042,'',247,270)
view(9028,'',76,83)
view(9028,'',198,205)
view(8703,'',101,149)
for n,l in enumerate(raw(8705),1):
    if n>1:print('module',n,Path(l.split('\t')[1].replace(chr(92),'/')).name)
# Compare static names only; the three arguments and two fields remain holder-supplied.
def fields(k,cls):
    c=next(c for c in ast.parse('\n'.join(raw(k))).body if isinstance(c,ast.ClassDef) and c.name==cls)
    return [e.target.id for e in c.body if isinstance(e,ast.AnnAssign)]
ck('Seed fields Q5',fields(8703,'Seed'),'number f_number gate draw_pair original ledger_root f_commit observed layout errors members'.split())
ck('Held fields Q5',fields(8703,'Held'),'batch f_sha cache_sha axis draws denominator seeds physical member_bytes'.split())
ck('Cells fields Q5',fields(8704,'Cells'),'seed source_sha path key menu_ref count member at'.split())
print('RESULT: PASS')
