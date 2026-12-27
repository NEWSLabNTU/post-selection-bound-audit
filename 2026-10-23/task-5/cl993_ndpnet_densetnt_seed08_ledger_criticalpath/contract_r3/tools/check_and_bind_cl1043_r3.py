import difflib,re
from pathlib import Path
P=Path(__file__).resolve().parents[1] if '__file__' in globals() and __file__!='<stdin>' else Path.cwd()
T=P.parents[1]
A=r'cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
N=r'cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md'
S=r'cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
O=r'cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt'
U=r'cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md'
contract={
11:[('m noise reading subset, and display-only curves (K1 and T1–T4).',N,42,'0.1')],
42:[('nine linear-quantile cuts defining P10 with search-right;',A,541,'0.5'),('v<0.5 is uncorrected, otherwise subtract fitted bias;',A,541,'0.5')],
45:[('alpha in {0.1,10,1000,100000,10000000};',A,358,'0.1'),('kappa={0.05,0.1,0.2,0.3,0.5,0.75,1};',A,362,'0.05 0.1 0.2 0.3 0.5 0.75')],
46:[('lambda={0.1,0.2,0.3,0.5,0.7,1,1.5,2};',A,358,'0.1 0.2 0.3 0.5 0.7 1.5')],
59:[('ADE(model)−ADE(CV);',A,529,'95%'),('ADE(model)−ADE(CV);',A,404,'0.025 0.975')],
60:[('not retraining-variance intervals;',A,404,'95%'),('use their registered 98.75% convention;',A,238,'98.75%')],
61:[('fixed across resamples [C02];',A,389,'1%')],
71:[('m are unchanged [C59];',N,42,'0.1 0.3 1.0 3.0'),('m are unchanged [C59];',N,54,'0.01')],
75:[('suppression/unavailable rules [C41][C200][C214].',S,123,'0.80 0.50')],
85:[('treating scenarios as independent).',A,244,'0.1 98.75%')],
91:[('(L = {value}).',S,123,'0.80 0.50')],
92:[('(L = {value}).',S,123,'0.80 0.50')],
102:[('the N1 and N1b curves at 0.3, 1.0 and 3.0 m;',N,42,'0.1 0.3 1.0 3.0'),('the N1 and N1b curves at 0.3, 1.0 and 3.0 m;',N,54,'0.01'),('with N2 without O [C70][C71][C72] |',O,4,'3.7264'),('with N2 without O [C70][C71][C72] |',O,5,'5.4493')],
103:[('products [C219].',N,42,'0.1'),('products [C219].',N,54,'0.01')],
104:[('with separate release and a separate access entry.',N,42,'0.3 1.0 3.0')],
106:[('是统筹提出。',U,18,'0.1')],
}
reader={12:[('候选数匹配版 [C60][C02][C216]。',N,42,'0.1'),('候选数匹配版 [C60][C02][C216]。',N,54,'0.01'),('曲线不进读法。',N,42,'0.3 1.0 3.0')]}
def sha(path):
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()
def build(stem,mapping,role):
    old=P/(stem+'_CL1041_R2.md')
    raw=old.read_bytes().decode('utf-8')
    body,claims=raw.split('\x60\x60\x60claims\n',1)
    rows=body.splitlines(keepends=True)
    orig=rows[:]
    additions=[]
    trace=[]
    if role=='contract':
        old106=rows[105]
        rows[105]=old106.replace('“同意曲线另读一次真值”；','“同意曲线另读一次真值”[C220]；').replace('是统筹建议、经负责人同意。','是统筹提出。')
        assert rows[105]!=old106
        rows[10]=rows[10].rstrip('\n')+' <!-- CL1043：r3 以审查工具 v6 核对。 -->\n'
    for line,items in mapping.items():
        grouped={}
        for anchor,src,n,nums in items:
            source=(T/src).read_text(encoding='utf-8-sig').splitlines()[n-1]
            tags=[]
            for num in nums.split():
                cid='C'+str(310+len(additions))
                literal='0.01' if num=='1%' else num.rstrip('%')
                m=re.search(r'(?<![\d.])'+re.escape(literal)+r'(?![\d.%]|\.\d)' if '%' not in num else r'(?<![\d.])'+re.escape(literal)+(r'(?![\d.]|%)' if num=='1%' else r'(?=%)'),source)
                if not m:
                    raise ValueError((line,src,n,num,source))
                # Anchor to the exact first occurrence on the source line, with a single numeric capture.
                regex='^.{'+str(m.start())+'}('+re.escape(literal)+')'
                fields=[cid,'value','T5\\'+src,str(n),regex,num,'exact','single']
                if num=='1%': fields.append('100')
                additions.append(' | '.join(fields)+'\n')
                tags.append('['+cid+']')
                trace.append(f'{role} | {line} | {num} | {cid} | T5\\{src}:{n}')
            grouped.setdefault(anchor,[]).extend(tags)
        for anchor,tags in grouped.items():
            s=rows[line-1]
            assert s.count(anchor)==1,(line,anchor)
            # Insert before delimiter so repeated anchored insertions preserve the anchor.
            if anchor[-1] in '.;。|':
                start=s.index(anchor)+len(anchor)-1
            else: start=s.index(anchor)+len(anchor)
            rows[line-1]=s[:start]+''.join(tags)+s[start:]
    marker='\x60\x60\x60\n'
    index=claims.rindex(marker)
    new=P/(stem+'_CL1043.md')
    result=''.join(rows)+'\x60\x60\x60claims\n'+claims[:index]+''.join(additions)+claims[index:]
    for i,(a,b) in enumerate(zip(orig,rows),1):
        if role=='contract' and i in (11,106):continue
        b=re.sub(r'\[C3\d\d\]','',b)
        assert a.encode()==b.encode(),i
    if role=='contract':
        assert re.sub(r'\[C3\d\d\]','',rows[10]).replace(' <!-- CL1043：r3 以审查工具 v6 核对。 -->','')==orig[10]
        assert '，是统筹提出。' in re.sub(r'\[C3\d\d\]','',rows[105])
    diff=''.join(difflib.unified_diff(raw.splitlines(keepends=True),result.splitlines(keepends=True),old.name,new.name))
    def persist(path,data):
        out=data.encode('utf-8')
        if path.exists(): assert path.read_bytes()==out,path
        else:
            with path.open('xb') as f:f.write(out)
    if __name__!='__dry__': persist(new,result)
    print('BYTE CHECK PASS',role,len(rows),sha(old),__import__('hashlib').sha256(result.encode('utf-8')).hexdigest())
    return diff,trace
q=build('WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE',contract,'contract')
r=build('R1_READER_SPEC_CANDIDATE',reader,'R1')
for p,data in [(P/'DIFF_CL1041_R2_TO_CL1043.diff',q[0]+r[0]),(P/'outputs'/'CL1043_VALUE_SOURCE_INDEX.txt','\n'.join(q[1]+r[1])+'\n')]:
    if __name__=='__dry__': continue
    if p.exists():assert p.read_bytes()==data.encode('utf-8')
    else:
        with p.open('xb') as f:f.write(data.encode('utf-8'))
