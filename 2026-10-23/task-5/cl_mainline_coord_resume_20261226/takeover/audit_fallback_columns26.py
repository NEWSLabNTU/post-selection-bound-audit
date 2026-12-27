"""Review local papers, receipts and the generated PC worksheet. Never resolve a worksheet input."""
import hashlib,ast,collections,json
from pathlib import Path
D=Path(r"cl1329_keyan11\b2_1226\pc_fallback_stage2_1226")
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
def file(k,path,h):
    b=Path(path).read_bytes()
    eq(k,hashlib.sha256(b).hexdigest(),h)
    return b
def report(n,m,r,total):
    p=D/(n+'.md')
    c=file('receipt',D/('CLAIMS_'+n+'.txt'),r).decode('utf8').splitlines()
    eq('tail',c[-1],'RESULT: PASS')
    eq('text binding',c[1],'draft sha256 after fill: '+m)
    t=file(n,p,m).decode('utf8').splitlines()
    pins={}
    for line in t:
        if ' | sha | ' not in line:continue
        k,ty,f,h=line.split(' | ')
        eq('local',f.startswith('T5\\') and '..' not in Path(f).parts,True)
        file(k,f[3:],h)
        eq(k+' reference',sum(l.startswith(k+' sha ') and l.endswith('expected '+h+' | observed '+h+' | MATCH') for l in c),1)
        pins[k]=(f[3:],h)
    eq(n+' files',len(pins),total)
    return pins
a=report('PLAN_AB_COLUMNS_PC_20261226','e62ffdb2002da70383c04f7ca35cd09277b0bc8f8684c13367e99b3dc4d62205','80977dc476f9d4aef31c191457d8f81c5ae6bae8f62be406e610905a3f9b2d7a',40)
b=report('FALLBACK_COLUMNS_HANDOFF_20261226','7bf6445eae0e9946925370f1f0950eca45cb212d729bfe9849a7dd870025dd22','b6b4ab10bfe2c4a1fb35a5757be04e6208ae675406c908f0a1100885a76c2574',48)
eq('plan pins retained',all(b[k]==v for k,v in a.items()),True)
def lines(k):return Path(b[k][0]).read_text(encoding='utf8').splitlines()
for k in ('C93','C95','C98','C110','C111','C114','C115'):
    eq(k+' return',lines(k)[-1],'exit observed 0 expected 0')
obs={}
for l in lines('C111')[5:32]:
    key,r=l.split(' observed ',1)
    obs[key]=r.split(' expected ',1)[0]
eq('distinct observations',len(obs),27)
no={arm+' '+kind:'ab-zero' for arm in ['CG','Sdonor','N6'] for kind in ['stored only','derived only']}
for arm in ('CG','S','Sdonor','N6'):
    no[arm+' amount']='ab-W'
    no[arm+' missing']='ab-column'
no.update({'true closure lost increment':'closed','unknown':'absence','record priority':'prefer-bit'})
for k,v in no.items(): eq(k,obs[k],v)
eq('distinct planned rejections',len(no),17)
cases=[(True,0,7,-1,0),(False,0,-3,1,2),(False,0,0,0,0),(False,0,5,0,0)]
effect=[]
for active,c,s,d,n in cases:
    use=c if active else s
    effect.append([use-u for u in [c,c if active else d,c if active else n,s]])
eq('true',ast.literal_eval(obs['paired']),[list(x) for x in zip(*effect[:3])])
eq('proxy',ast.literal_eval(obs['proxy effects']),[[x] for x in effect[3]])
eq('N6 legacy control toy',ast.literal_eval(obs['legacy control']),[s if n==0 else 0 for active,c,s,d,n in cases[:3]])
eq('two routes',ast.literal_eval(obs['independent roles']),(5,5.0005))
eq('true gate with zero, A CG and Z S',[ast.literal_eval(obs['true gates'])[r][i] for r,i in ((0,0),(1,2))],[1,1])
g=json.loads(Path(b['C113'][0]).read_bytes())
eq('code for review',g['code_for_review'],{k:b[v][1] for k,v in [('columns.py','C96'),('fallback.py','C41'),('run_fb.py','C44')]})
eq('G reference',g['g_ref'],b['C58'][1])
eq('models/seeds',{(r['model'],r['seed']) for r in g['rows']}=={(m,s) for m in ['AutoBot','NDPNet','Wayformer','DenseTNT'] for s in range(20261006,20261009)},True)
eq('rows',len(g['rows']),12)
files=[p for row in g['rows'] for p in row['files_for_review']]
eq('names only',(len(files),len(set(files))),(24,24))
eq('roles',dict(collections.Counter(p.split('/')[-1] for p in files)),dict(zip(['seed.json','actions.jsonl','SEED_AGGREGATES.json','ARM_GAINS.csv','window_quantities.csv','REDUCED.bin'],[6,6,3,3,3,3])))
eq('public hints only',sum(len(r['public_hint']) for r in g['rows']),4)
eq('unresolved CG',sum(r['gate']['CG|F0']=='unresolved' for r in g['rows']),12)
reader=file('reader version',r'cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py','520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e').decode('utf8').splitlines()
eq('reader encoder',reader[40].strip(),'return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False).encode("utf8")')
for l in lines('C44'):
    if 'return json.dumps(x,' in l: enc=l.strip()
eq('adapter encoder',enc,"return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')+b'\\n'")
sample=[['A',0],['B',1]]
orig=json.dumps(sample,ensure_ascii=False,sort_keys=True,allow_nan=False).encode('utf8')
here=json.dumps(sample,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')+b'\n'
eq('sample same content',json.loads(orig),json.loads(here))
eq('sample equal bytes',orig==here,False)
eq('sample interchangeable hashes',hashlib.sha256(orig).digest()==hashlib.sha256(here).digest(),False)
print('CLOSE local handoff only')
