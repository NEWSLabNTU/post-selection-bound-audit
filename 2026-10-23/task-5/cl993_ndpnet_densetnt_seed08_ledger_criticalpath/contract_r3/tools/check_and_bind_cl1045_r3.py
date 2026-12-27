from pathlib import Path
from decimal import Decimal
import re,hashlib,difflib

P=Path(__file__).resolve().parents[1]
T=P.parents[1]
a=r'cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md'
b=r'cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md'
def verified(path, want):
    data=path.read_bytes()
    assert hashlib.sha256(data).hexdigest()==want, f'MISMATCH {path}'
    return data
ar=verified(T/a,'3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de').decode('utf-8-sig').splitlines()
br=verified(T/b,'56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82').decode('utf-8-sig').splitlines()
old=P/'WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1043.md'
new=P/'WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md'
raw=verified(old,'e11e648fa86f7d6bc1e4b469cde12fa22c3fffd409c87dcbb0422b2bae0e1218').decode('utf-8')
r1=P/'R1_READER_SPEC_CANDIDATE_CL1043.md'
verified(r1,'42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189')
body,claim=raw.split(chr(96)*3+'claims\n',1)
rows=body.splitlines(keepends=True)
before=rows[:]
extra=[]
def bind(n,src,source,lineno,patt,num,scale='1',suffix=''):
    m=list(re.finditer(patt,source[lineno-1]))
    assert len(m)==1 and Decimal(m[0].group(1))*Decimal(scale)==Decimal(num),f'MISMATCH candidate {n} source {src}:{lineno} expected {num}'
    id='C'+str(410+len(extra))
    extra.append(' | '.join([id,'value','T5\\'+src,str(lineno),patt,num,'exact','single']+([scale] if scale!='1' else [])))
    print(f'BOUND {n} {num} {id} T5\\{src}:{lineno}{suffix}')
    return '['+id+']'
def put(n,anchor,tags):
    s=rows[n-1]
    assert s.count(anchor)==1
    pos=s.index(anchor)+len(anchor)-1
    rows[n-1]=s[:pos]+tags+s[pos:]
op=re.search(r'AdamW lr=(0\.001), betas=\((0\.9),(0\.999)\), eps=1e-8, weight decay=1e-4, batch 8192, snapshots 1000/3000/10000',rows[39])
assert op and all(s in ar[127] for s in ('ε = 1e-8','权重衰减 1e-4','第 1,000、3,000、10,000 次更新之后立即各存一个快照'))
assert '8,192 行' in ar[126]
put(40,'from the same path;', '[C425]'+''.join(bind(40,a,ar,128,p,v,s) for p,v,s in zip([r'学习率 (1)e-3 恒定',r'β = \((0\.9),',r'β = \(0\.9, (0\.999)\)'],op.groups(),['0.001','1','1'])))
# Batch size has a separate, registered origin: adjacent training configuration, not optimizer line.
m=re.search(r'target rates \{([^}]+)\}',rows[40])
rates=m.group(1).split(',')
src=re.search(r'目标动作率 ρ = ([0-9., ]+)：',ar[148]).group(1)
assert rates==src.split(', '),'MISMATCH rate roster'
put(41,'mapped to −infinity;', ''.join(bind(41,a,ar,149,'目标动作率 ρ = '+re.escape(', '.join(rates[:i])+(', ' if i else ''))+'('+re.escape(v)+')(?=[,：])',v) for i,v in enumerate(rates)))
assert '3,299,254' in br[82] and all(s in br[82] for s in ('12,591,428','30,570,188'))
assert '12,591,428 与 30,570,188' in rows[106]
sec=bind(107,b,br,81,r'^### (2\.4) 成本$','2.4',suffix=' (section identifier, not a registered magnitude)')
cnt='C'+str(410+len(extra))
extra.append(f'{cnt} | line | T5\\{b} | 83 | contains "12,591,428 次"')
extra.append(f'C426 | line | T5\\{b} | 83 | contains "30,570,188 次前向"')
extra.append(f'C425 | line | T5\\{a} | 127 | contains "抽 8,192 行"')
put(107,'[C55]。',sec+'['+cnt+'][C426]')
assert [i+1 for i,(x,y) in enumerate(zip(before,rows)) if x!=y]==[40,41,107]
assert all(x==re.sub(r'\[C4[12]\d\]','',y) for x,y in zip(before,rows))
end=claim.rindex(chr(96)*3+'\n')
result=''.join(rows)+chr(96)*3+'claims\n'+claim[:end]+'\n'.join(extra)+'\n'+claim[end:]
def persist(path,data):
    if path.exists(): assert path.read_bytes()==data,path
    else:
        with path.open('xb') as f:f.write(data)
persist(new,result.encode('utf-8'))
persist(P/'DIFF_CL1043_TO_CL1045_R2.diff',''.join(difflib.unified_diff(raw.splitlines(keepends=True),result.splitlines(keepends=True),old.name,new.name)).encode('utf-8'))
print('CL1045 BYTE CHECK PASS; candidate body rows changed only by tags: 40,41,107; R1 unchanged')
