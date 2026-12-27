"""Render the existing CL1201 diagnostic log and deployment receipts. No input or database access."""
from pathlib import Path
import json,hashlib,sys,re
w=Path(__file__).resolve().parent
d=w.parent
t=d.parent
rec=d/'n0_entry/records'
f=rec/sys.argv[1]
lines=f.read_text().splitlines()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rel=lambda p:'T5'+chr(92)+str(p.relative_to(t))
out={}
for i,l in enumerate(lines):
    if re.fullmatch('[0-9a-f]{64}  (two|p1|p2).json',l):
        k=l.split()[1]; data=lines[i+1].encode()
        if hashlib.sha256(data).hexdigest()!=l[:64]:raise ValueError(k)
        out[k]=json.loads(data)
        with (w/k).open('xb') as g:g.write(data)
def row(name,g):
    return [name,g['rows'],'NA' if 'vs formal' in name else g['bitwise_equal'],len(g['choice']),g['max60'],g['max30'],g['score'],g['over1e3'],g['over1e5']]
two=out['two.json'];p1=out['p1.json'];p2=out['p2.json']
rows=[row('two vs formal S0',two['formal']),row('two N1 vs own S0',two['N1_native']),row('two N2 S0 vs own S0',two['N2_native']),row('p1 vs formal S0',p1['formal']),row('p2 vs formal S0',p2['formal']),row('p2 vs p1',p2['repeat'])]
exact=rec/sys.argv[2]
items=[json.loads(l[6:]) for l in exact.read_text().splitlines() if l.startswith('EXACT ')]
for i,m in zip([0,3,4,5],items):
    rows[i][2]=m['combined_equal']
    rows[i].extend([m['xy_equal'],m['scores_equal']])
for i in [1,2]:rows[i].extend(['NA','NA'])
tsv=w/'MEASUREMENTS_133.tsv'
with tsv.open('x',encoding='utf8',newline='') as g:
    print('comparison','rows','combined_equal_rows','changed_top','max60_m','max30_m','max_score','over_1e-3_60','over_1e-5_60','xy_equal','scores_equal',sep='\t',file=g)
    for x in rows:print(*x,sep='\t',file=g)
print(tsv.read_text())
files=[f,tsv,w/'two.json',w/'p1.json',w/'p2.json',w/'read1201.py',w/'sums133',w/'CL1220_133.tsv',w/'CL1220_139.tsv',rec/'cl1201_put133_01',rec/'cl1201_start133_15102117',rec/'cl1201_deps133_15101705',w/'env139_02.txt',w/'env139_03.txt',w/'cuda139_02.txt',rec/'cl1201_envsize_15102435',rec/'cl1201_sizes133_15102520',w/'numerical133.sh',w/'start133.sh',w/'formal_s0_20261008.json',w/'formal_s0_20261008.npz',d/'ndp_n1zero118/code/check_ndp.py',d/'ndp_n1zero118/code/n0_ledger_r5.py',next(t.glob('cl1201*/DISPATCH*md')),next(t.glob('cl1246*/SUPPLEMENT*FORMAL_S0_r3.md')),next(t.glob('cl1220*/DEPLOYMENT_RULE_CL1220.md')),w/'facts139_01.txt',w/'inventory_pc.py',Path(__file__).resolve(),d/'cl1179_checks/outputs/SPLIT_118_01.txt',d/'cl1179_checks/outputs/SPLIT_243_01.txt']
claims=[f'C{i:02} | sha | {rel(p)} | {sha(p)}' for i,p in enumerate(files,1)]
claims+= [f'C32 | output | {rel(f)} | regex ^JOB_END rc=0  | exactly 1',f'C33 | output | {rel(files[10])} | regex ^MATCH 5926$ | exactly 1',f'C34 | output | {rel(files[7])} | regex MATCH | exactly 5926',f'C35 | output | {rel(files[8])} | regex UNVERIFIED | exactly 5926','N01 | nocode | Disposition and limits of the requested diagnostic only']
for i,q in enumerate([exact,w/'exact_s0.py',w/'exact133.sh',w/'identity133.sha256'],36):claims.append(f'C{i} | sha | {rel(q)} | {sha(q)}')
claims.append(f'C40 | output | {rel(exact)} | regex ^ORIGINAL_MAXIMA_AND_INDEX_COUNTS_MATCH$ | exactly 1')
body="""# CL1201 section 3 | NDPNet 20261008 | 133 and 139
Tier 1 - A mistaken equivalence claim could contaminate the formal run. Hold production and retain the diagnostic evidence.
Action: read-only

Scope and instructions [C24][C25][C26]. The 133 terminal log and exact JSON outputs are retained [C01][C03][C04][C05][C32]. See [MEASUREMENTS_133.tsv](MEASUREMENTS_133.tsv) for full precision [C02][C29].

## Measurements and scope

Each full pass used 5858 windows. For the two full passes against the original 243 S0 reference, and for the second pass against the first, the counts below are independent of the tolerance decision [C01][C02][C20][C21].

| Comparison | Rows | Equal rows | Changed first choice | Rows over 1e-3 m in 60 frames | Evidence |
|---|---|---|---|---|---|
"""
for x in rows:body+=f'| {x[0]} | {x[1]} | {x[2]} | {x[3]} | {x[7]} | [C02] |\n'
body+="""
The original cross-host equality counter compared index bytes of different widths. Disregard that counter in the original JSON [C06][N01]. The corrected S0 count requires equal integer indices, identical little-endian float64 coordinates for all six modes and 60 frames, and identical bytes for all six float64 scores [C36][C37]. A separate read-only pass on the stored outputs and staged reference reproduced the coordinate maxima, score maxima and index-change counts [C36][C38][C39][C40]. The two N1 and N2 diagnostic rows use the original same-host counters [C03][C06].

N1 and N2 were confined to the two windows. The N2 comparison covers the S0 key only, with key and value checks on the other actions. There is no cross-host D or R comparison here [C03][C06]. Historical same-host pairs for 08 on 118 and 243 cover the first 30 frames only. Their maximum coordinate differences were 26070 and 22820 nanometres respectively [C30][C31]. No production authorization or use of these outputs [N01].

## Deployment evidence

133 numerical stage only. The executor verified 5926 listed files with 5926 matches, zero missing, zero conflicts and zero unverified within the list [C07][C08][C10][C11][C12][C33][C34]. The manifest includes the installed interpreter as observed on 133, not a byte match to the 243 environment. Verification time with offset and the tmux start are in the start record [C11][C18][C19]. CL1220 inventory was assembled from the original observations [C28].

139 initial inventory before CL1246A only. All 5926 proposed rows remain unverified for activation. At that snapshot there had been no deployment or run [C09][C35][N01]. Existing packages and storage [C13][C14][C15][C27]. Missing torch_cluster and torch_scatter, with differing PyTorch, torchvision, Triton, cuDNN and NCCL versions [C14][C15][C16]. The measured compressed component set on 133 was 2089788036 bytes before inputs, source and job files [C17]. A PC transfer in two legs plus the 2656825634 input bytes, 131253759 weight and config bytes and 34405695 S0 bytes would total 7002061160 bytes before source and job files. This is a route-specific estimate, not a minimum over all compression methods [C08][C10][C17][N01].
"""
ticks=chr(96)*3
dest=w/'REPORT_CL1201_NUMERICAL_133_139.md'
dest.open('xb').write((body+'\n'+ticks+'claims\n'+'\n'.join(claims)+'\n'+ticks+'\n').encode())
for p in [dest,*files[:5],*files[7:9]]:print(p,sha(p))

