from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'RESOURCE_RULE_PARALLEL_20261228.md','ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d','643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')
import re,json
B=D.parent
topics=re.compile('FALLBACK|NDP_FIRST_BINDING|WOMD_FOUR_FIELDS|WOMD_FIRST_ID|W4ID241|BYTE27|CARD243|CARDS_AND_NONLABEL|R5_FOUR|R5_SUPP|DESIGN_SUPP|B3_SPEED|CUSTODY_PC|PAPER_RECEIPTS|GATE|SAME_(FIRST|TOP)|PAIR.*BAND|UPPER_BOUND|B3_HANDOFF|BATCH3|COORDINATOR_UPDATE_20261226_r3',re.I)
deny=re.compile('DENSE|DONOR|PRIVATE|SEALED|RESTRICTED|SECRET|MTR|HOLDOUT|TRUTH|VIEWER|SINGLE_ROW|OWNER_ONCE|trace.cuts',re.I)
def names(text):
    return sorted({n for n in re.findall(r'[\w.-]+\.(?:md|txt)\b',text,re.I) if topics.search(n) and not deny.search(n) and not n.startswith('CLAIMS_')})
def enum(a):
    for p in sorted(a.glob('*.md')):
        if p.is_symlink() or deny.search(p.name): continue
        if a==A and (not topics.search(p.name) or not p.name.startswith(('RECEIPT','RULING','PREP','DISPATCH','CLOSE','CORRECTION','PAPER','COORDINATOR_UPDATE','RESOLVE','HANDOFF','STATUS','TAKEOVER'))):continue
        print('admin name only',p.relative_to(T),'has adjacent name',p.with_name('CLAIMS_'+p.stem+'.txt').is_file())
print('Administrative names only, top level for the entrusted work in the coordinator handover and matching PC admin folders. No recursive contents.')
enum(A)
for d in sorted(B.glob('pc_*')):
    if not d.is_dir() or d.is_symlink() or deny.search(d.name) or d==D:continue
    if re.search(r'handover|handoff|four|field|fallback|ndp_first|id[en]|byte27|speed|supp|accept|b3|mech|r5|step1|plan|schedule',d.name,re.I):
        enum(d)
print('current thread only',log)
with log.open('rb') as f:
    bound=f.seek(0,2)
    f.seek(0)
    for i,b in enumerate(f,1):
        if f.tell()>bound:break
        if b'20261226' not in b and b'20261227' not in b and b'20261228' not in b:continue
        p=json.loads(b).get('payload',{})
        if p.get('type')!='message':continue
        msg='\n'.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if (p.get('role')=='assistant' and p.get('phase')=='final_answer') or '<codex_delegation>' in msg:
            tags=names(msg)
            if tags: print('thread',i,p.get('role'),tags)
print('names are not proof of approval; check existing bindings')
