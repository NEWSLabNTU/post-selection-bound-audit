# Assembles the CL713 consultation packet: English body with [@key] references + verbatim excerpts located by a
# snippet in each source file. Nothing is typed from the sources. Derived from build_packet_cl703_r7.py (table part removed).
# The excerpt list is read from excerpts_cl713.tsv (key, label, source key, snippet), tab-separated. Run inside the task folder.
import re,hashlib
T5='..'
SRC={
 'SE':'cl131_post_seed2_tools/tools/cl131/semantics.py',
 'LE':'cl131_post_seed2_tools/tools/cl131/ledger.py',
 'SC':'cl131_post_seed2_tools/tools/cl131/scoring.py',
 'AM':'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',
 'RB':'cl131_post_seed2_tools/REPORT_CL131_B.md',
 'WF':'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',
 'NA':'cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md',
 'CF':'cl286_noise_controls_execution/amendment02/authority/CODE_FREEZE_CL286.md',
 'PA':'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md',
 'HO':'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',
 'RU':'cl685_design_r8_handoff/RULINGS_2026-11-28_0852_three_items.md',
 'CN':'cl684_design_r7_section8/count_forwards_cl684_run1.txt',
}
EX=[]
for ln in open('excerpts_cl713.tsv',encoding='utf-8').read().split('\n'):
    if not ln.strip() or ln.startswith('#'): continue
    key,name,sk,snip=ln.split('\t')
    EX.append((key,name,SRC[sk],snip))
LINEREF = re.compile(r"(\b[\w.-]+\.(?:py|sh|md|json|txt|yaml|yml|cfg):\d+)|(第\s*\d+\s*(?:–|-|至)?\s*\d*\s*行)")
EXPECT = re.compile(r"\b(exactly|must see|expect(?:ed)?|must print|must show)\b|(?<![-\w])only\b(?![.。)）])|恰好|必须看到|应当看到|预期|唯一|仅", re.I)
HEX=re.compile(r'\b[0-9a-f]{64}\b')
def snippet(text):
    for seg in re.split(r'[|"]',text):
        seg=seg.strip()
        if len(seg)>=6: return seg[:28].rstrip()
    segs=[s.strip() for s in re.split(r'[|"]',text) if s.strip()]
    if segs: return max(segs,key=len)
    raise SystemExit('no snippet: '+text[:40])
keys=[e[0] for e in EX]; assert len(set(keys))==len(keys)
shas={}
for _k,_n,rel,_s in EX: shas[rel]=hashlib.sha256(open(T5+'/'+rel,'rb').read()).hexdigest()
BASE=len(EX)+10
srcs=sorted(shas.items())
TAG={k:'C%03d'%i for i,k in enumerate(keys,1)}
ex_lines=[];claims=[]
for i,(key,name,rel,snip) in enumerate(EX,1):
    L=open(T5+'/'+rel,'rb').read().decode('utf-8').replace('\r','').split('\n')
    hits=[k for k,l in enumerate(L,1) if snip in l]
    assert len(hits)>=1 and len({L[k-1] for k in hits})==1,(key,snip,hits)
    n=hits[0]; text=L[n-1].strip(); tag=TAG[key]
    assert not HEX.findall(text),(key,'64-hex digest inside an excerpt')
    shown=[]
    for seg in re.split(r'(?<=[.。;；!?！？])(\s+)',text):
        if seg.strip() and shown and (EXPECT.search(seg) or LINEREF.search(seg)) and tag not in seg:
            seg='['+tag+'] '+seg
        shown.append(seg)
    ex_lines.append('- [%s] %s: %s'%(tag,name,''.join(shown)))
    claims.append('%s | line | T5\\%s | %d | contains "%s"'%(tag,rel.replace('/','\\'),n,snippet(text)))
for j,(rel,dg) in enumerate(srcs,1):
    claims.append('C%03d | sha | T5\\%s | %s'%(BASE+j,rel.replace('/','\\'),dg))
src='\n'.join('- [C%03d] %s'%(BASE+j,rel) for j,(rel,dg) in enumerate(srcs,1))
body=open('body_packet_cl713.md',encoding='utf-8').read()
used=set(re.findall(r'\[@(\w+)\]',body))
assert used<=set(keys),used-set(keys)
print('excerpts not referenced in the body:',sorted(set(keys)-used))
body=re.sub(r'\[@(\w+)\]',lambda m:'['+TAG[m.group(1)]+']',body)
for key,val in (('@@SOURCES@@',src),('@@EXCERPTS@@','\n'.join(ex_lines))):
    assert body.count(key)==1,key
    body=body.replace(key,val)
out=body.rstrip('\n')+'\n\n```claims\n'+'\n'.join(claims)+'\n```\n'
open('PACKET_BATCH_POSITION_r1.md','w',encoding='utf-8',newline='\n').write(out)
print('PACKET',hashlib.sha256(out.encode('utf-8')).hexdigest(),len(out.encode('utf-8')),'excerpts',len(EX),'sources',len(srcs))
