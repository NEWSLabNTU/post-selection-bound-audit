"""Scoped PC acceptance and three blank renderings. No site code or data."""
import json
import sys
from hashlib import sha256
from pathlib import Path
from types import ModuleType

folder=Path(__file__).parent
def equal(name,x,y):
    print(name,'observed',x,'expected',y)
    if x!=y:
        raise AssertionError(name)
def negative(name,func,reason):
    try:
        func()
    except ValueError as err:
        equal(name,str(err),reason)
    else:
        raise AssertionError(name)
def digest(b):
    return sha256(b).hexdigest()
def define(raw,name):
    module=ModuleType(name)
    exec(compile(raw,name,'exec',dont_inherit=True),vars(module))
    return module
def main():
    files=[Path(__file__),folder/'body30j.py',folder/'records/plan.txt',folder/'evidence.json']
    equal('pins',len(sys.argv)-1,len(files))
    raw=[p.read_bytes() for p in files]
    for f,b,h in zip(files,raw,sys.argv[1:]):
        equal('before '+f.name,digest(b),h)
    rows={n:(p,h) for n,p,h in json.loads(raw[3])['rows']}
    def source(n):
        p,h=rows[n]
        b=Path(p).read_bytes()
        equal('C%d'%n,digest(b),h)
        return b
    m=define(raw[1],'body30j')
    refs=define(source(8724),'origin_ready')
    # References reads only its byte arguments. No paths in the declarations are used.
    refs_by_seed=refs.references(source(8060),source(8061))
    answer,application,index=source(8625),source(8408),source(8097)
    preview=m.bodies(answer,application,index)
    rows0=[json.loads(x) for x in preview]
    equal('1 approved identity',[(r['owner_decision'],r['application']) for r in rows0],
          [(refs.DECISION,refs.ORDER)]*3)
    negative('1 owner byte',lambda:m.bodies(answer[:-1]+bytes([answer[-1]^1]),application,index),
             'owner decision or application')
    equal('2 order',tuple(r['seed'] for r in rows0),refs.SEEDS)
    for seed,r in zip(refs.SEEDS,rows0):
        equal('2 original basis '+str(seed),r['source_basis']==refs.basis(seed,refs_by_seed[seed]),True)
        equal('2 program and scope '+str(seed),
              (r['registration'],r['program'],r['page'],r['arm']),
              (refs.PLAN,refs.ENGINE,refs.FROZEN_PAGE,refs.ARM))
    negative('2 catalog byte',lambda:m.bodies(answer,application,index[:-1]+bytes([index[-1]^1])),
             'catalog')
    equal('3 blank names',[(r['batch'],r['issue']) for r in rows0],[(None,None)]*3)
    equal('3 predecessor condition',[r['predecessor_seeds'] for r in rows0],
          [[],[20261006],[20261006,20261007]])
    names=('fixture-A','fixture-B','fixture-C')
    def render(ids):
        return m.bodies(answer,application,index,batch='fixture',issues=ids)
    example=render(names)
    equal('3 named identifiers',[json.loads(r)['issue'] for r in example],list(names))
    negative('3 old issue',lambda:render((names[0],'wf20261007_a01',names[2])),'fresh issue names')
    tokens=(b'fixture1',b'fixture2',b'fixture3')
    got=m.attach('fixture',names,example,tokens)
    equal('4 identity',[(s,i,b is example[j],d is tokens[j]) for j,(s,i,b,d) in enumerate(got)],
          [(s,i,True,True) for s,i in zip(refs.SEEDS,names)])
    negative('4 duplicated original',lambda:m.attach('fixture',names,example,
             (tokens[0],tokens[0],tokens[2])),'six distinct originals')
    for f,h in zip(files,sys.argv[1:]):
        equal('after '+f.name,digest(f.read_bytes()),h)
    for s,b in zip(refs.SEEDS,preview):
        path=folder/('DRAFT_%d.txt'%s)
        with path.open('xb') as out:
            out.write(b)
        equal('blank '+path.name,digest(path.read_bytes()),digest(b))
    print('PASS 4 new comparisons with negative cases, 3 unsigned texts. No issuance.')
if __name__=='__main__':
    main()
