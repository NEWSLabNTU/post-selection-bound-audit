"""Only checks the new request and its static bindings. Never imports the target modules."""
from pathlib import Path
import ast
import sys
import json
import hashlib
import copy
ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent

def h(b):
    return hashlib.sha256(b).hexdigest()

def test(name, actual, expected):
    print(name, 'observed', actual, 'expected', expected, flush=True)
    if actual != expected:
        raise ValueError(name)

def shape(fn):
    return ([a.arg for a in fn.args.args if a.arg != 'self'],[a.arg for a in fn.args.kwonlyargs])

def method(src,cls,name):
    body=ast.parse(src).body
    if cls:
        body=next(n.body for n in body if isinstance(n,ast.ClassDef) and n.name==cls)
    return next(n for n in body if isinstance(n,ast.FunctionDef) and n.name==name)

def callshape(node):
    return ([n.id for n in node.args], [n.arg for n in node.keywords])

def main():
    files=[Path(__file__).resolve(), HERE/'records/refs.json', HERE/'REQUEST_NW_30G.md', HERE/'PLAN_G.tsv']
    test('pins',len(sys.argv)-1,len(files))
    for f,pin in zip(files,sys.argv[1:]):
        test(f.name,h(f.read_bytes()),pin)
    rows=json.loads(files[1].read_text('utf8'))
    refs={n:(p,d) for n,p,d in rows}
    test('ordinary evidence count',(len(rows),len(refs)),(44,44))
    data={}
    for n,(p,d) in refs.items():
        b=(ROOT/p).read_bytes()
        test('C'+str(n),h(b),d)
        data[n]=b
    for doc,receipt in ((8600,8601),(8446,8447),(8448,8449),(8281,8282),(8277,8278),(8413,8414),
                        (35,36),(8611,8610),(8613,8612),(8614,8615),(8616,8617)):
        lines=data[receipt].decode('utf8').splitlines()
        test('pair '+str(doc),(lines[1],lines[-1]),('draft sha256 after fill: '+h(data[doc]),'RESULT: PASS'))
    for manifest,loader,depth,picks in [(46,48,7,[(21,21),(24,24),(30,30),(11,11),(44,44)]),
                                        (12,11,6,[(17,21),(18,18),(19,19),(20,24),(26,30)])]:
        root=(ROOT/refs[loader][0]).parent
        test('relative root '+str(loader),root.parents[depth],ROOT)
        test('manifest path',root/'records/sources.txt',ROOT/refs[manifest][0])
        test('manifest pin in loader',refs[manifest][1].encode() in data[loader],True)
        lines=data[manifest].decode('utf8').splitlines()
        for slot,n in picks:
            row=tuple(lines[slot-1].split())
            test('manifest '+str(manifest)+' slot '+str(slot),row,refs[n])
            test('other pin does not match',row==(refs[n][0],'0'*64),False)
    text=files[2].read_text('utf8')
    blocks=[p.split('```',1)[0] for p in text.split('```python\n')[1:]]
    tree=ast.parse('\n'.join(blocks))
    calls=[s.value for s in tree.body if isinstance(s,ast.Assign)]
    test('custodian operations',[ast.unparse(s.func) for s in calls],['bind','p.prior','adapt','p.returned'])
    for call,(n,cls,name) in zip(calls,[(48,None,'bind'),(48,'Endpoint','prior'),(44,None,'adapt'),(48,'Endpoint','returned')]):
        spec=shape(method(data[n],cls,name))
        if name=='returned':
            test('original Endpoint.returned parameter names',spec[0],['original','packet'])
            spec=(['original','batch'],spec[1])
        test(name+' positional and keyword order',callshape(call),spec)
        test(name+' keyword source names',all(k.arg==k.value.id for k in call.keywords),True)
        wrong=copy.deepcopy(call)
        wrong.keywords[-1].arg='unexpected_field'
        test(name+' wrong field matches',callshape(wrong)==spec,False)
    for n in (49,10,8438):
        table=[line.split('\t') for line in data[n].decode('utf8').splitlines()]
        matches=[x for x in table if x[:2]==['nuPlan_dev','Wayformer']]
        test('cell count C'+str(n),len(matches),1)
        print('original cell row',n,matches[0])
    test('case-sensitive scope',b"('nuPlan_dev','Wayformer'): 'development_batch'" in data[48],True)
    test('no stale file',h(files[0].read_bytes()),sys.argv[1])
    print('PASS request only, no import or execution of original code')

if __name__=='__main__':
    main()
