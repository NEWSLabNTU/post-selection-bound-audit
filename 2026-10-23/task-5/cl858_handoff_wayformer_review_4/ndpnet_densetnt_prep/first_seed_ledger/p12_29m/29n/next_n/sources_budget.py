"""No member or identity access. Compare citations in administrative documents only."""
from pathlib import Path
from hashlib import sha256
import re,ast
D=Path(__file__).resolve().parent
T=D.parents[5]
F=D.parents[2]
X=F/'cl1118_inputs'
E=F/'cl1169_export'
A=D.parents[3]/'post_checkpoint_executor/work'
fin=X/'DELIVERY_NDP08_LEDGER_FINAL_20261214.md'
delivery=E/'DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md'
def text(p):return p.read_text(encoding='utf-8-sig')
def pin(p):return sha256(p.read_bytes()).hexdigest()
def claim(p,i):
    z,=[r for r in text(p).splitlines() if r.startswith(i+' | sha | ')]
    return z.split(' | ')[-1]
def ck(k,b):
    print(k,'observed',b,'expected True')
    if b is not True:raise ValueError(k)
q=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
for p,h in [(q/'contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md','e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),(q/'p12_29m/dense_m.py','321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422'),
 (T/'cl1329_keyan11/b2_1226/b2_item4b_01.py','b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683'),
 (fin,'a18dd274a46bc9da80f60e302699f41bea53b295731ae6efcd4789388b61a50c'),
 (X/'verify.py',claim(fin,'C22')),(X/'bundle.py',claim(fin,'C24')),
 (E/'records/metrics.txt',claim(delivery,'C11'))]:
    ck(p.name,pin(p)==h)
for f in ('run.py','emit.py','independent.py','summary.py'):
    ck(f, text(E/'records/metrics.txt').splitlines().count(f+' '+pin(E/f))==1)
src=text(E/'run.py')
ck('same prior admin table pin',claim(fin,'C01') in src)
ck('three-seed loop',"['20261006','20261007','20261008']" in src and 'for f in facts:' in src)
ck('same raw receipt and check','origin_receipt_utf8=r.decode(),origin_readback_utf8=sign.decode()' in src)
ck('raw producer metadata',pin(A/'predict_ledger_r4.py')==claim(A.parent/'REVIEW_WOMD_AB_R5.md','C06'))
def encoded(s):
    loop,=[n for n in ast.walk(ast.parse(s)) if isinstance(n,ast.For) and ast.unparse(n.target)=='mode']
    return ast.unparse(loop.iter)=='range(6)' and ast.unparse(loop.body[0])=='buf.extend(row[11][960 * mode:960 * mode + 480])'
s=text(E/'emit.py')
ck('six full slices',encoded(s))
ck('extra frame rejected',not encoded(s.replace('mode+480','mode+496')))
import json
O=T/'cl_mainline_coord_resume_20261226/takeover'
Q=text(O/'P12_BUDGET_29N.md').splitlines()
def admin(code):
    s,=[r.split(' | ') for r in Q if r.startswith(code+' | sha | T5\\')]
    p=T/s[2][3:]
    ck(code,pin(p)==s[-1])
    return p
report=admin('C6173')
req=admin('C6174')
proof=json.loads(text(req))['origin_proof']
r=text(report)
for code,key in [('source.py','checker'),('sources.json','sources')]:
    pair=re.findall(r'^post '+re.escape(code)+r' observed=\s*([a-f0-9]{64}) expected=\s*([a-f0-9]{64})',r,re.M)
    print('linked ordinary',key,pair==[(proof[key],proof[key])])
print('post linked directly',proof['receipt']==pin(report))
for k in ('top8 and nested6 exact','reject nested spread','cutoff and projection','single wire','features prior independent correspondence'):
    ck(k,k+' observed=' in r)
ck('increment exit','exit observed=0 expected=0' in r)
reference=ast.literal_eval(ast.parse(text(D.parent/'reference_n.py')).body[0].value)
for role,k in [('cache','cache_sha'),('native','roster'),('features','features_sha')]:
    print('prior input and named origin',role,reference['INPUTS'][k]==proof[role])
ck('approved program reference',pin(D.parent/'reference_n.py')==claim(D.parent/'HANDOFF_NDP_P12_29N.md','C209'))
ck('same first reference inputs',reference['INPUTS']['roster']!=reference['INPUTS']['cache_sha'])
print('RESULT: PASS')
