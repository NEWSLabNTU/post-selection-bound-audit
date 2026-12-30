from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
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
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "3018": [
  "cl1329_keyan11/primary_29a/block_29g/HANDOFF_BLOCK_29G.md",
  "dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633"
 ],
 "3019": [
  "cl1329_keyan11/primary_29a/block_29g/CLAIMS_HANDOFF_BLOCK_29G.txt",
  "73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a"
 ],
 "3020": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIRST_PAIR_29H.md",
  "fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"
 ],
 "3021": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIRST_PAIR_29H.txt",
  "84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"
 ],
 "3022": [
  "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_PRIMARY29_20261229.md",
  "06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4"
 ],
 "3023": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "3024": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "3025": [
  "cl1329_keyan11/deep_1225/sec2/deep_dt_b_02.py",
  "dfe7f157843669b41efb597f7c6b2c2df845192d7f849d98495034a1c76aeaf9"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for i in (3020,2902,3022,3023,3018,3024,3025):
    rows=doc(i) if i in (3020,3018) else raw(i)
    for j,s in enumerate(rows,1):
        if s.startswith(chr(96)*3+'claims'):break
        if i in (3020,2902,3022) or i==3018 and '覆盖' in s or i in (3024,3025) and s.startswith(('def ','class ')):
            print(i,j,s)
for name,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
    doclines=read(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h)
    print('工具',name,h)
    for j,s in enumerate(doclines,1):print(name,j,s)
print('RESULT: PASS')
