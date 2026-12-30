"""30G administrative verifier; no imports or execution of inspected modules."""
import ast,sys,hashlib,json,copy
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def check(label,a,b):
    print(label,"observed",a,"expected",b,flush=True)
    if a!=b:raise ValueError(label)
check('static reader pinned',sha(Path(__file__).read_bytes()),sys.argv[1])
for leaf,pin in {"FORMAL_B_30G.tsv":"80b2869d317908d8d694b107cb47d37eb2f24cd45618faa3eb64f19e81526309","REQUEST_30G.json":"1e848239ac162b4abaebb988a1f2ef73929874ee10f4db8998363b09c2847deb","BASIS_30G.tsv":"0febe4955b9e825d6997a3566d82932e7d1603d2f99d768cfdda0ace4b922aad"}.items():
    check(leaf,sha((D/leaf).read_bytes()),pin)
evidence={};by_key={}
for record in (D/'BASIS_30G.tsv').read_text('utf8').splitlines():
    tag,path,pin,role=record.split('\t')
    p=T/path
    check(tag+'.literal',p==p.resolve() and tag not in evidence,True)
    raw=p.read_bytes()
    check(tag+'.bytes',sha(raw),pin)
    evidence[tag]=raw.decode('utf-8-sig')
    by_key[tag]=(path,pin)
check('public evidence count',len(evidence),30)
for i in (1,4,6,8,10,13,15,17):
    tag='C%02d'%i
    r=evidence['C%02d'%(i+1)].splitlines()
    check(tag+'.filled',r[1],'draft sha256 after fill: '+by_key[tag][1])
    check(tag+'.receipt',r[-1],'RESULT: PASS')
for tag,n,literal in [('C01',8,'正式 B'),('C08',31,'.formal_b(original, index, rows)'),('C12',6,'本批无可核回件'),('C13',28,'不能直接充当 A04 入口'),('C17',24,'投影必须在入参前已经隔离'),('C19',6,'p.formal_b(original, index, rows)')]:
    check(tag+'.row'+str(n),literal in evidence[tag].splitlines()[n-1],True)
source=[line.split('\t') for line in (D/'FORMAL_B_30G.tsv').read_text('utf8').splitlines()[1:]]
spec=json.loads((D/'REQUEST_30G.json').read_bytes())
def links(items):
    if len(items)!=11 or len({p for p,*rest in items})!=11:return False
    for n,(p,h,z,y) in enumerate(items,20):
        if (p,h)!=by_key['C%02d'%n]:return False
        for tag,index in [('C21',z),('C23',y)]:
            if index=='-':
                if n in ([20,21] if tag=='C21' else [20,21,22,23]):continue
                return False
            if evidence[tag].splitlines()[int(index)-1].split()!=[p,h]:return False
    return True
check('full two-manifest mapping',links(source),True)
bad=copy.deepcopy(source)
bad[-1][3]='25'
check('one changed Q5 line',links(bad),False)
for top,list_tag,depth in [('C20','C21',7),('C22','C23',6)]:
    path=T/by_key[top][0]
    check(top+'.root',path.parent.parents[depth]==T,True)
    check(top+'.manifest',path.parent/'records'/'sources.txt'==T/by_key[list_tag][0],True)
    check(top+'.pin',by_key[list_tag][1] in evidence[top],True)
mods={Path(p).stem:ast.parse(evidence['C%02d'%n]) for n,(p,*rest) in enumerate(source,20) if p.endswith('.py')}
check('modules',len(mods),9)
for stem,tree in mods.items():
    foreign=set()
    for node in ast.walk(tree):
        if isinstance(node,ast.Import):foreign.update(a.name for a in node.names)
        if isinstance(node,ast.ImportFrom):foreign.add(node.module)
    check(stem+'.unresolved',sorted(foreign-set(mods)-sys.stdlib_module_names),[])
endpoint=next(x for x in mods['bind_q7'].body if isinstance(x,ast.ClassDef) and x.name=='Endpoint')
def permitted(doc):
    if (doc['purpose'],doc['job'],doc['domain'],doc['model'],doc['view'])!=('review_only','A04','WOMD','DenseTNT','F0-29'):return False
    if any(doc[k] is not None for k in ('grant','issue_number','remote_action')):return False
    if doc['entry']!=by_key['C20'][0] or doc['software']!='FORMAL_B_30G.tsv':return False
    return True
check('administrative scope',permitted(spec),True)
bad=dict(spec,grant='untrusted')
check('cannot grant',permitted(bad),False)
def compatible(expression,expected,member=True):
    expr=ast.parse(expression).body[0].value
    box=endpoint if member else mods['bind_q7']
    method=next(n for n in box.body if isinstance(n,ast.FunctionDef) and n.name==expected)
    if not isinstance(expr,ast.Call) or not isinstance(expr.func,ast.Attribute) or expr.func.attr!=expected:return False
    args=[x.arg for x in method.args.args][int(member):]
    kws=[x.arg for x in method.args.kwonlyargs]
    if [x.arg for x in expr.keywords]!=kws:return False
    # The caller's converted_triple is the positional parameter named packet.
    # Preserve order and require both the formal signature and the local binding.
    if expected=='returned':
        if args!=['original','packet']:return False
        args=['original','converted_triple']
    if [x.id for x in expr.args]!=args:return False
    return expr.func.value.id==('p' if member else 'bind_q7')
check('binding',compatible(spec['bind'],'bind',False),True)
for choice,name in zip(spec['choices'],('prior','returned','formal_b'),strict=True):
    check(name+'.exact',compatible(choice['invoke'],name),True)
check('wrong method',compatible(spec['choices'][2]['invoke'].replace('formal_b','returned'),'formal_b'),False)
print('No inspected program executed. Prior receipts and prepared code do not certify station inputs.')
