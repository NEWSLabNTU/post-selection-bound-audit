# Assembles the consultation packet: English body + verbatim excerpts read from the source files + a number table
# read from the stored output of theta_bands_cl686.py. Nothing is typed by hand from the sources.
import re,hashlib
T5='..'
EX=[ # (short name, relative path, line)
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',70),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',71),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',200),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',201),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',213),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',219),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',220),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',221),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',222),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',223),
 ('Stage-2 registration amendment (frozen)','cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',225),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',18),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',19),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',20),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',21),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',80),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',84),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',85),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',86),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',88),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',36),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',379),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',380),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',381),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',88),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',90),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',91),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',92),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',93),
 ('AutoBot policy-stage report (development set)','cl231_policy_stage_real_run/REPORT_CL231.md',102),
 ('AutoBot policy-stage report (development set)','cl231_policy_stage_real_run/REPORT_CL231.md',111),
 ('AutoBot policy-stage report (development set)','cl231_policy_stage_real_run/REPORT_CL231.md',954),
 ('Third-model survey gate record','cl654_cl649_report_gate/GATE_CL649_REPORT_r2.md',9),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',95),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',375),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',384),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',385),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',386),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',387),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',388),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',389),
 ('Wayformer replication plan v1.0 candidate 2','cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',340),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',21),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',78),
 ('Held-out round-2 registration (frozen)','cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',80),
 ('Wayformer replication plan v0.2','cl192_wayformer_plan/WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md',87),
]
LINEREF = re.compile(r"(\b[\w.-]+\.(?:py|sh|md|json|txt|yaml|yml|cfg):\d+)|(第\s*\d+\s*(?:–|-|至)?\s*\d*\s*行)")
EXPECT = re.compile(r"\b(exactly|must see|expect(?:ed)?|must print|must show)\b|(?<![-\w])only\b(?![.。)）])|恰好|必须看到|应当看到|预期|唯一|仅", re.I)
def snippet(text):
    for seg in re.split(r'[|"]',text):
        seg=seg.strip()
        if len(seg)>=6: return seg[:28].rstrip()
    raise SystemExit('no snippet: '+text[:40])
ex_lines=[];claims=[];shas={}
for _n,_rel,_l in EX: shas[_rel]=hashlib.sha256(open(T5+'/'+_rel,'rb').read()).hexdigest()
DG={dg:'C%02d'%(60+j) for j,(rel,dg) in enumerate(sorted(shas.items()),1)}
for i,(name,rel,n) in enumerate(EX,1):
    raw=open(T5+'/'+rel,'rb').read()
    shas[rel]=hashlib.sha256(raw).hexdigest()
    text=raw.decode('utf-8').replace('\r','').split('\n')[n-1].strip()
    tag='C%02d'%i
    if 'GATE_CL649' in rel:
        text=text[text.index('“'):text.index('”')+1]   # the quoted paper sentence only
    shown=[]
    for seg in re.split(r'(?<=[.。;；!?！？])(\s+)',text):
        if seg.strip() and shown and (EXPECT.search(seg) or LINEREF.search(seg)) and tag not in seg:
            seg='['+tag+'] '+seg
        for h in re.findall(r'\b[0-9a-f]{64}\b',seg):
            seg='['+DG[h]+'] '+seg
        shown.append(seg)
    ex_lines.append('- [%s] %s: %s'%(tag,name,''.join(shown)))
    claims.append('%s | line | T5\\%s | %d | contains "%s"'%(tag,rel.replace('/','\\'),n,snippet(text)))
k=len(EX)
for j,(rel,dg) in enumerate(sorted(shas.items()),1):
    claims.append('C%02d | sha | T5\\%s | %s'%(60+j,rel.replace('/','\\'),dg))
src_list='\n'.join('- [C%02d] %s'%(60+j,rel) for j,(rel,dg) in enumerate(sorted(shas.items()),1))
# number table from the stored script output
run='../cl686_design_r8/theta_bands_cl686_run2.txt'
rt=open(run,encoding='utf-8').read()
rows=[];cur=None;QS=[]
for l in rt.split('\n'):
    m=re.match(r'(theta[1-4]) row_line',l)
    if m: cur=m.group(1)
    m=re.match(r'\s+(sys1|sys2|sys3|mean3)\s+pt=(\S+) band=\[(\S+),(\S+)\] half=(\S+) se=(\S+) q=(\S+) half_over_DELTA=(\S+)',l)
    if m:
        assert abs(float(m.group(5))-float(m.group(6))*float(m.group(7)))<0.01*float(m.group(5))+2e-3,l   # half-width = q * se
        QS.append(float(m.group(7)))
        rows.append('| %s | %s | %s | %s to %s | %s | %s | %s | %s |'%(cur,m.group(1),m.group(2),m.group(3),m.group(4),m.group(5),m.group(6),m.group(7),m.group(8)))
assert len(rows)==16
table='| theta | system | point (mm) | nominal 98.75% band (mm) | half-width (mm) | se (mm) | q | half-width / Delta |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join(rows)
claims.append('C71 | sha | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | '+hashlib.sha256(open(run,'rb').read()).hexdigest())
claims.append('C72 | sha | T5\\cl686_design_r8\\theta_bands_cl686.py | '+hashlib.sha256(open('../cl686_design_r8/theta_bands_cl686.py','rb').read()).hexdigest())
body=open('body_packet_cl689_r3.md',encoding='utf-8').read().replace('[P','[C')
for key,val in (('@@QMIN@@','%.3f'%min(QS)),('@@QMAX@@','%.3f'%max(QS)),('@@EXCERPTS@@','\n'.join(ex_lines)),('@@TABLE@@',table),('@@SOURCES@@',src_list)):
    assert body.count(key)==1,key
    body=body.replace(key,val)
out=body.rstrip('\n')+'\n\n```claims\n'+'\n'.join(claims)+'\n```\n'
open('PACKET_DIRECTION_READING_r4.md','w',encoding='utf-8',newline='\n').write(out)
print('PACKET',hashlib.sha256(out.encode('utf-8')).hexdigest(),len(out.encode('utf-8')),'excerpts',k)
