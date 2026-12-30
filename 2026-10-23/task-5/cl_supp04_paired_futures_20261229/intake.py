from pathlib import Path
import hashlib, sys, datetime
R=Path(__file__).resolve().parent
T=R.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def eq(key,got,want):
    print(key,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit('stop '+key)
def receipt(d,r):
    eq(r.name,r.is_file(),True)
    lines=r.read_text('utf8').splitlines()
    eq('adjacent PASS',lines[-1],'RESULT: PASS')
    eq('filled',lines[1],'draft sha256 after fill: '+sha(d))
print(datetime.datetime.now().astimezone(),sys.version,sha(Path(__file__)))
a=T/'cl_mainline_coord_resume_20261226'/'takeover'
d=a/'SIGNED_AND_DISPATCH_SUPP04_29J.md'
r=a/'CLAIMS_SIGNED_AND_DISPATCH_SUPP04_29J.txt'
receipt(d,r)
eq(d.name,sha(d),'c9edde327972d67b5f479399d332366f293476e56cd49ce18125847917548658')
eq(r.name,sha(r),'b230c8ad3ab3653148a37384c6a087b62b5b05bf74408ff0f78bd19aecde7b62')
ps={}
for row in d.read_text('utf8').splitlines():
    if ' | sha | ' not in row: continue
    cid,typ,name,h=row.split(' | ')
    f=T/name[3:]
    ps[cid]=f
    eq(cid+' '+name,sha(f),h)
    eq('receipt '+cid,any(x.startswith(cid+' sha ') and x.endswith('expected '+h+' | observed '+h+' | MATCH') for x in r.read_text('utf8').splitlines()),True)
eq('claims',len(ps),12)
receipt(ps['C4552'],ps['C4553'])
receipt(ps['C4550'],ps['C4551'])
for line in ps['C27'].read_text('utf8').splitlines():
    name,h=line.split()
    eq(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
for line in (R/'records/fit.tsv').read_text('utf8').splitlines():
    f,h=line.split()
    eq(f,sha(ps['C4555'].parent/f),h)
for line in ps['C4552'].read_text('utf8').splitlines():
    if line.split(' | ')[0] not in ['C01','C02','C03','C04','C09','C10','C11','C12','C13','C14','C15','C43']:continue
    c,t,n,v,*args=line.split(' | ')
    f=T/n[3:]
    if t=='sha':eq('r5 '+c,sha(f),v)
    else:eq('r5 '+c, args[0][10:-1] in f.read_text('utf8').splitlines()[int(v)-1],True)
for file,h in [('gate_all','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),('commit_gate','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
    eq(file,sha(T/'cl958_reviewer_tools_v6/r3'/(file+'.py')),h)
print('STEP0 MATCH')
