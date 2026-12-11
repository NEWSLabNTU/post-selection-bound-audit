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
]
def snippet(text):
    for seg in re.split(r'[|"]',text):
        seg=seg.strip()
        if len(seg)>=6: return seg[:28].rstrip()
    raise SystemExit('no snippet: '+text[:40])
ex_lines=[];claims=[];shas={}
for i,(name,rel,n) in enumerate(EX,1):
    raw=open(T5+'/'+rel,'rb').read()
    shas[rel]=hashlib.sha256(raw).hexdigest()
    text=raw.decode('utf-8').replace('\r','').split('\n')[n-1].strip()
    tag='P%02d'%i
    ex_lines.append('- [%s] %s: %s'%(tag,name,text))
    claims.append('%s | line | T5\\%s | %d | contains "%s"'%(tag,rel.replace('/','\\'),n,snippet(text)))
k=len(EX)
for j,(rel,dg) in enumerate(sorted(shas.items()),1):
    claims.append('S%02d | sha | T5\\%s | %s'%(j,rel.replace('/','\\'),dg))
src_list='\n'.join('- [S%02d] %s'%(j,rel) for j,(rel,dg) in enumerate(sorted(shas.items()),1))
# number table from the stored script output
run='../cl686_design_r8/theta_bands_cl686_run2.txt'
rt=open(run,encoding='utf-8').read()
rows=[];cur=None
for l in rt.split('\n'):
    m=re.match(r'(theta[1-4]) row_line',l)
    if m: cur=m.group(1)
    m=re.match(r'\s+(sys1|sys2|sys3|mean3)\s+pt=(\S+) band=\[(\S+),(\S+)\] half=(\S+) se=\S+ q=\S+ half_over_DELTA=(\S+)',l)
    if m: rows.append('| %s | %s | %s | %s to %s | %s | %s |'%(cur,m.group(1),m.group(2),m.group(3),m.group(4),m.group(5),m.group(6)))
assert len(rows)==16
table='| theta | system | point (mm) | nominal 98.75% band (mm) | half-width (mm) | half-width / Delta |\n|---|---|---|---|---|---|\n'+'\n'.join(rows)
claims.append('T01 | sha | T5\\cl686_design_r8\\theta_bands_cl686_run2.txt | '+hashlib.sha256(open(run,'rb').read()).hexdigest())
claims.append('T02 | sha | T5\\cl686_design_r8\\theta_bands_cl686.py | '+hashlib.sha256(open('../cl686_design_r8/theta_bands_cl686.py','rb').read()).hexdigest())
body=open('body_packet_cl689.md',encoding='utf-8').read()
for key,val in (('@@EXCERPTS@@','\n'.join(ex_lines)),('@@TABLE@@',table),('@@SOURCES@@',src_list)):
    assert body.count(key)==1,key
    body=body.replace(key,val)
out=body.rstrip('\n')+'\n\n```claims\n'+'\n'.join(claims)+'\n```\n'
open('PACKET_DIRECTION_READING.md','w',encoding='utf-8',newline='\n').write(out)
print('PACKET',hashlib.sha256(out.encode('utf-8')).hexdigest(),len(out.encode('utf-8')),'excerpts',k)
