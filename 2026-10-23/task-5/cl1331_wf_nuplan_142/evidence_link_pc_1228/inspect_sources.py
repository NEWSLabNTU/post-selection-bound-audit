"""This job's positive list only. No discovery by filenames or unpinned links."""
import ast,contextlib,hashlib,json,re,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
T5=D.parents[1]
ROOT=T5/'cl_mainline_coord_resume_20261226/takeover'
JOB='BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228'
ACTIVE=('wf.r2.day_bands','wf.r2.stat_inference','wf.r2.postlabel_analysis',
        'wf.secondary22.secondary_r2','wf.cosine22.bands','after','choice','post',
        'link','sections','joint','cal2','flow','core','join','six','daily3',
        'transfer_join','cosine_join')
ORDER='71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4'
def same(k,x,y):
    print(k,'observed',repr(x),'expected',repr(y),flush=True)
    if x!=y:raise AssertionError(k)
def pin(f,h):
    b=f.read_bytes()
    same(str(f.relative_to(T5)),hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf8')
def tags(text):
    return {i:(T5/p[3:],h) for i,_,p,h in (s.split(' | ') for s in text.splitlines() if ' | sha | ' in s)}
def receipt(tag,doc,text):
    same(tag+' post-fill',text.splitlines()[1],'draft sha256 after fill: '+hashlib.sha256(doc.encode()).hexdigest())
    same(tag+' end',text.splitlines()[-1],'RESULT: PASS')
def main():
    proof=pin(ROOT/('CLAIMS_'+JOB+'.txt'),'786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032')
    doc=pin(ROOT/(JOB+'.md'),ORDER)
    receipt('order',doc,proof)
    index=tags(doc)
    ids='C13 C1800 C2003 C2591 C2592 C27 C2878 C2879 C2880 C2881 C2883 C3000 C3022 C3023 C3024 C3028'.split()
    src={i:pin(*index[i]) for i in ids}
    same('own allowed subset',len(src),16)
    print('C3027 unopened, unclassified evidence judgment. No mixed or other-role files retrieved.')
    receipt('parallel',src['C2591'],src['C2592'])
    receipt('parent',src['C2878'],src['C2879'])
    same('instruction in administrative record','01a2b87f-bfe5-7d42-b7c5-cd32974295e5' in src['C3000'],True)
    print('inherited only',src['C2883'].splitlines()[-1])
    previous=tags(src['C2878'])
    same('parent unchanged',previous['C123'],index['C2881'])
    same('pin list unchanged',previous['C109'],index['C3022'])
    manifest={n:(T5/p[3:],h) for n,p,h in (z.split('\t') for z in src['C3022'].splitlines())}
    same('source references',len(manifest),29)
    selected={n:manifest[n] for n in ACTIVE}
    for n,tag in [('three','C110'),('wire','C111'),('final','C112'),('parent','C123')]:
        selected[n]=previous[tag]
    code={n:pin(*ref) for n,ref in manifest.items()}
    for n in ('three','wire','final','parent'):
        code['active_'+n]=pin(*selected[n])
    definitions={}
    matches=[]
    names={'Host','P7','Capture','Batch','Reader','Writer','acquire','put_once','read','commit',
           'submit','finish','populate','open_new','check_saved','save','store','run','complete',
           'deliver','push','readback','verify','load_primary','primary_commit'}
    term=re.compile(r'同模态|同首选|same[_ -]?(?:mode|top|modal)|\bB4\b|H_same|mode[_ -]?switch',re.I)
    for n,body in code.items():
        tree=ast.parse(body.lstrip('\ufeff'))
        defs=[f'{o.name}@{o.lineno}' for o in ast.walk(tree)
              if isinstance(o,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))]
        definitions[n]=defs
        print('source',n,'selected symbols',','.join(v for v in defs if v.split('@')[0] in names))
        for i,line in enumerate(body.splitlines(),1):
            m=term.search(line)
            if m:matches.append((n,i,m.group()))
    print('B4 term occurrences in named pure software',matches,'observation, no extrapolation')
    for n,key in [('fixture','p7_module=cap'),('fixture','cap.push(h'),('fixture','def commit('),
                  ('flow_fixture','open_means='),('after','host.finish()'),('after','commit_or_raise(result)'),
                  ('post','class Capture'),('post','self.rows.clear()'),('active_parent','services.reader.read'),
                  ('active_parent','wire.run('),('active_wire','self.identify()')]:
        seen=[i for i,l in enumerate(code[n].splitlines(),1) if key in l]
        print('interface',n,key,seen)
        same(n+' '+key,bool(seen),True)
    for i,t in [(43,'max D'),(45,'同模态 H'),(55,'同模态上界'),(56,'概率加权'),(57,'minADE@6'),
                (70,'结构零'),(104,'同模态最优'),(308,'取首个最高')]:
        same('B4 plan L'+str(i)+' '+t,t in src['C3028'].splitlines()[i-1],True)
    same('administrative scope L24','不能用不换首选的原赢家贡献代替限制后重新择优' in src['C2003'].splitlines()[23],True)
    version={n:dict(path=str(f.relative_to(T5)).replace('\\','/'),sha256=h) for n,(f,h) in selected.items()}
    same('active prior modules including parent',len(version),23)
    for filename,item in [('VERSIONS.json',version),('symbols.json',definitions)]:
        with (D/filename).open('x',encoding='utf8',newline='\n') as out:
            json.dump(item,out,sort_keys=True,indent=2)
            out.write('\n')
    print('PASS local administrative and source subset only. No reader authorization or deployment inferred.')
if __name__=='__main__':
    (D/'records').mkdir()
    with (D/'records/source.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
