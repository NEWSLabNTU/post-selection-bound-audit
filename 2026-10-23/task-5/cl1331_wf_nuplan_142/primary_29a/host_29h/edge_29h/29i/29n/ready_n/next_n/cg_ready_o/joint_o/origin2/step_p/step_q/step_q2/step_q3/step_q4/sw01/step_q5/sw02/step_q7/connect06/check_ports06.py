"""Static analysis only. No execution of target code, mock activations or server access."""
import ast
import hashlib
from pathlib import Path
import sys

D = Path(__file__).parent
refs = [
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/program_q7.py",
  "4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/link_q5.py",
  "4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a"
 ]
]
def equal(key, found, want):
    print(key,'observed',found,'expected',want, flush=True)
    if found!=want:
        raise AssertionError(key)

def raw(p, pin):
    b=p.read_bytes()
    equal(p.name,hashlib.sha256(b).hexdigest(),pin)
    return b

_,own,plan_pin,mount_pin,entry_pin,scope_pin=sys.argv
raw(Path(__file__),own)
plan=raw(D/'PLAN06.tsv',plan_pin).decode('utf8').splitlines()
raw(D/'SCOPE06.txt',scope_pin)
m=ast.parse(raw(D/'mount06.py',mount_pin))
e=ast.parse(raw(D/'p09_load06.py',entry_pin))
q,l=[ast.parse(raw(Path(p),h)) for p,h in refs]
planned=[row.split('\t')[0] for row in plan if row.startswith('P') and row[1:3].isdigit()]
equal('plan names',planned,['P%02d'%n for n in range(1,13)])

def get(tree,name):
    for part in name.split('.'):
        tree,=[f for f in tree.body if getattr(f,'name',None)==part]
    return tree

def obj(tree,name):
    return next(a.value.value for a in tree.body if isinstance(a,ast.Assign)
                and getattr(a.targets[0],'id',None)==name)

def call(fn,method):
    matches=[x for x in ast.walk(fn) if isinstance(x,ast.Call) and ast.unparse(x.func)==method]
    equal(fn.name+' '+method+' count',len(matches),1)
    return matches[0]

def kwargs(node):
    return {k.arg:ast.unparse(k.value) for k in node.keywords}

def port(fn,target,sig,args):
    node=call(get(e,fn),target)
    got=[ast.unparse(a) for a in node.args]
    equal(target+' args',got,args)
    params=get(q if target!='link.read_program' else l,sig).args
    equal(target+' positional arity',len(args),len(params.args)-(1 if '.' in sig else 0))
    expected={a.arg:a.arg for a in params.kwonlyargs}
    if target=='role.parent':
        expected['loader']='loader06'
    equal(target+' keyword count',len(node.keywords),len(expected))
    return args,got,expected,kwargs(node)

tested=[]
def property_check(name,actual,expected,key,edit):
    equal(name+' original',actual,expected)
    neg=actual.copy()
    neg[key]=edit
    equal(name+' changed fields',sum(neg[k]!=actual[k] for k in actual),1)
    equal(name+' wrong declaration accepted',neg==expected,False)
    tested.append(name)

def kw_case(name,result,key,edit):
    expected_args,actual_args,want,found=result
    equal(name+' positions',actual_args,expected_args)
    property_check(name,found,want,key,edit)

# Negatives are changes to one field of an in-memory syntax projection, not to files.
def constants():
    return dict(name=obj(m,'MODULE'),entry=obj(m,'DIGEST'),match=obj(e,'_NAME'),
                program=obj(e,'PROGRAM'),link=obj(e,'LINK'),catalog=obj(e,'CATALOG'))
property_check('P01',constants(),dict(name='p09_load06',entry=entry_pin,match='p09_load06',
               program=refs[0][1],link=refs[1][1],
               catalog='ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55'),
               'entry',scope_pin)
mount=get(m,'mount')
equal('verified before named publication',
      'hashlib.sha256(raw).hexdigest() != DIGEST' in ast.unparse(mount) and
      call(mount,'exec').lineno < call(mount,'sys.modules.setdefault').lineno,True)
kw_case('P02',port('read_program','link.read_program','read_program',[]),'index','installation')
active=port('_current','q7.activate','activate',[])
kw_case('P03',active,'attest_origins','attest_loaded')
kw_case('P04',active,'process','None')
kw_case('P05',port('source06','role.source','_Role.source',[]),'witness','custody')
args,got,want,found=port('holder06','role.holder','_Role.holder',['FIRST'])
property_check('P06',dict(found,seed=got[0]),dict(want,seed=args[0]),'seed','next_seed')
kw_case('P07',port('deliver06','source.transfer','_Source.transfer',['FIRST']),'pid','entry')
branches={}
for n in get(m,'supervisor_entry').body:
    if isinstance(n,ast.If):
        equal('role inputs',[a.id for a in n.test.left.elts],['main_name','role'])
        context,role=ast.literal_eval(n.test.comparators[0])
        branches[context]=role
        branches[context+' target']=n.body[0].value.func.attr
property_check('P08',branches,{'__mp_main__':'child','__mp_main__ target':'arm_child06',
               '__main__':'parent','__main__ target':'parent06'},'__mp_main__','parent')
loader=get(e,'loader06')
equal('unwrapped module loader',([a.arg for a in loader.args.args],loader.decorator_list),(['seed'],[]))
kw_case('P09',port('_parent_args','role.parent','_Role.parent',['plan','FIRST']),'loader','supply')
route={name:call(get(e,name),'_current').args[0].value for name in
       ('source06','holder06','arm_child06','parent06')}
property_check('P10',route,dict(source06='source',holder06='holder',arm_child06='child',
               parent06='parent'),'arm_child06','parent')
equal('arm does not ask for member inputs',any(isinstance(n,ast.Call) and
      ast.unparse(n.func)=='supply' for n in ast.walk(get(e,'arm_child06'))),False)
kw_case('P11',port('_child_args','role.child_fields','_Role.child_fields',['plan','FIRST']),
        'authority','provider')
guards=[n for n in loader.body if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call)]
late=call(loader,'supply')
equal('one provider after both guards',len(guards)==2 and all(n.lineno<late.lineno for n in guards),True)
projection={'member':obj(e,'FIRST'),'query':ast.unparse(late.args[0]),
            'pid':'current[0] == os.getpid()' in ast.unparse(guards[1]),
            'seed':'seed == FIRST' in ast.unparse(guards[1]),
            'spent':'_TAKE.acquire(False)' in ast.unparse(guards[0]),
            'consume':any(ast.dump(n)==ast.dump(ast.parse('current, _CHILD = _CHILD, None').body[0])
                          and n.lineno<guards[1].lineno for n in loader.body)}
property_check('P12',projection,dict(member=20261006,query='seed',pid=True,seed=True,spent=True,consume=True),
               'member',20261007)
equal('coverage',tested,planned)
for name,tree in [('mount06',m),('p09_load06',e)]:
    print(name,'calls in source',sorted({ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)}))
raw(Path(__file__),own)
print('PASS static only. No role, simulator, old test, user input, data, deployment or network invoked.')
