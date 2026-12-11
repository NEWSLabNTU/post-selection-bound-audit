# Assembles consultation packet r7: English body with [@key] references + verbatim excerpts located by a unique
# snippet in each source file + the per-system U table generated from the stored report. Nothing is typed from the sources.
# The excerpt list is read from excerpts_cl703_r6.tsv (key, label, source key, snippet), tab-separated.
import re,hashlib
T5='..'
SRC={
 'PR':'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md',
 'A3':'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md',
 'A4':'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md',
 'AM':'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',
 'V70':'cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md',
 'PM':'cl162_policy_pipeline_code/PROMPT_CL162_policy_pipeline_code.md',
 'RP':'cl162_policy_pipeline_code/REPORT_CL162.md',
 'C231':'cl231_policy_stage_real_run/REPORT_CL231.md',
 'R238':'cl238_post_policy_rulings_and_B/RULINGS_2026-11-17_0931_0933_venue_and_AB.md',
 'C244':'cl244_correction_cheap_spi_ensemble/REPORT_CL244.md',
 'C259':'cl259_direction_prior_selection_controls/REPORT_CL259.md',
 'C152':'cl152_seed2_oracle_descriptives/REPORT_CL152.md',
 'HO':'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',
}
EXTRA={'12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085':'cl183_seed1_cross_seed_and_slices/REPORT_CL183.md',
       '4e71e829470c9b4253ba96df60bed892b9f97afcad91fe2a237e70573ab0df83':'cl172_additivity_and_cheap_estimators/REPORT_CL172.md'}
EX=[]
for ln in open('excerpts_cl703_r6.tsv',encoding='utf-8').read().split('\n'):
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
    segs=[s.strip() for s in re.split(r'[|"]',text) if s.strip()]  # short table cells: take the longest one
    if segs: return max(segs,key=len)
    raise SystemExit('no snippet: '+text[:40])
keys=[e[0] for e in EX]; assert len(set(keys))==len(keys)
shas={}
for _k,_n,rel,_s in EX: shas[rel]=hashlib.sha256(open(T5+'/'+rel,'rb').read()).hexdigest()
for dg,rel in EXTRA.items():
    assert hashlib.sha256(open(T5+'/'+rel,'rb').read()).hexdigest()==dg,rel
BASE=len(EX)+10
srcs=sorted(shas.items()); refd=sorted((rel,dg) for dg,rel in EXTRA.items())
DG={dg:'C%03d'%(BASE+j) for j,(rel,dg) in enumerate(srcs+refd,1)}
TAG={k:'C%03d'%i for i,k in enumerate(keys,1)}
ex_lines=[];claims=[]
for i,(key,name,rel,snip) in enumerate(EX,1):
    L=open(T5+'/'+rel,'rb').read().decode('utf-8').replace('\r','').split('\n')
    hits=[k for k,l in enumerate(L,1) if snip in l]
    # a row repeated verbatim in several tables is taken at its first line
    assert len(hits)>=1 and len({L[k-1] for k in hits})==1,(key,snip,hits)
    n=hits[0]; text=L[n-1].strip(); tag=TAG[key]
    for h in HEX.findall(text): assert h in DG,(key,h)
    shown=[]
    for seg in re.split(r'(?<=[.。;；!?！？])(\s+)',text):
        if seg.strip() and shown and (EXPECT.search(seg) or LINEREF.search(seg)) and tag not in seg:
            seg='['+tag+'] '+seg
        for h in set(HEX.findall(seg)): seg='['+DG[h]+'] '+seg
        shown.append(seg)
    ex_lines.append('- [%s] %s: %s'%(tag,name,''.join(shown)))
    claims.append('%s | line | T5\\%s | %d | contains "%s"'%(tag,rel.replace('/','\\'),n,snippet(text)))
for j,(rel,dg) in enumerate(srcs+refd,1):
    claims.append('C%03d | sha | T5\\%s | %s'%(BASE+j,rel.replace('/','\\'),dg))
src='\n'.join('- [C%03d] %s'%(BASE+j,rel) for j,(rel,dg) in enumerate(srcs,1))
src+='\n\nFiles named by digest inside an excerpt (not otherwise used):\n\n'+'\n'.join('- [C%03d] %s'%(BASE+len(srcs)+j,rel) for j,(rel,dg) in enumerate(refd,1))
num=r'(-?[0-9.]+(?:e-?[0-9]+)?)'
LR=open(T5+'/'+SRC['C231'],encoding='utf-8').read().replace('\r','').split('\n')
D=float(re.search(r'Δ = ([0-9.]+) mm',LR[101]).group(1))
rows=[];sec=None;reach=0;reach_mean=0
for i,l in enumerate(LR,1):
    m=re.match(r'#### (\S+)',l)
    if m: sec=m.group(1)
    if l.startswith('| 1_U 带 |') and sec in ('G_direct','H_cv','P_del','R_swap'):
        b=[tuple(map(float,x)) for x in re.findall(r'\['+num+', '+num+r'\]',l)]
        assert len(b)==4 and LR[i-2].startswith('| 1_U |')
        pts=[float(x) for x in LR[i-2].split('|')[2:6]]
        for k,lab in enumerate(('system 1','system 2','system 3','three-system mean')):
            hit=b[k][1]>=D
            if k<3: reach+=hit
            else: reach_mean+=hit
            rows.append('| %s | %s | %.3f | %.3f to %.3f | %.3f | %s |'%(sec,lab,pts[k],b[k][0],b[k][1],(b[k][1]-b[k][0])/2,'yes' if hit else 'no'))
assert len(rows)==16
table='| policy | system | U (mm) | nominal band (mm) | half-width (mm) | upper end at or above Delta |\n|---|---|---|---|---|---|\n'+'\n'.join(rows)
summary='Delta read from the report: %.3f mm. Per-system bands with upper end at or above Delta: %d of 12. Three-system-mean bands with upper end at or above Delta: %d of 4.'%(D,reach,reach_mean)
body=open('body_packet_cl703_r7.md',encoding='utf-8').read()
used=set(re.findall(r'\[@(\w+)\]',body))
assert used<=set(keys),used-set(keys)
print('excerpts not referenced in the body:',sorted(set(keys)-used))
body=re.sub(r'\[@(\w+)\]',lambda m:'['+TAG[m.group(1)]+']',body)
for key,val in (('@@UTABLE@@',table),('@@USUMMARY@@',summary),('@@SOURCES@@',src),('@@EXCERPTS@@','\n'.join(ex_lines))):
    assert body.count(key)==1,key
    body=body.replace(key,val)
out=body.rstrip('\n')+'\n\n```claims\n'+'\n'.join(claims)+'\n```\n'
open('PACKET_PLANTED_SIGNAL_r7.md','w',encoding='utf-8',newline='\n').write(out)
print('PACKET',hashlib.sha256(out.encode('utf-8')).hexdigest(),len(out.encode('utf-8')),'excerpts',len(EX),'sources',len(srcs))
