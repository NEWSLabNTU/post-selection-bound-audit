"""New local join only. Parse the launcher without invoking it. No I/O port."""
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
from hashlib import sha256
from types import SimpleNamespace
import ast,json,re,sys,threading,traceback
from datetime import datetime

D=Path(__file__).absolute().parent
T=D.parents[8]
hashof=lambda data:sha256(data).hexdigest()
wire=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
def eq(label,actual,expected):
    print(label,'expected',expected,'observed',actual,flush=True)
    if type(actual)!=type(expected) or actual!=expected:
        raise ValueError(label)

def main():
    body=(D/'host30.py').read_bytes()
    tree=ast.parse(body)
    calls=lambda t:[(ast.unparse(z.func),z) for z in ast.walk(t) if isinstance(z,ast.Call)]
    fn={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
    literals={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
              and isinstance(n.targets[0],ast.Name) and n.targets[0].id in
              ('PIN','ORDER','BASIS','OP','CHAIN','ROOT','RUNTIME','TX','TRANSPORT','PERIOD','IMAGE','REQUEST','ORIGINAL')}
    codes=literals['PIN']
    launcher=(D/'invoke30.ps1').read_text('utf8')
    boot=launcher.split('$boot=@"\n')[1].split('\n"@')[0]
    bt=ast.parse(boot)
    eq('boot reads measured file only',hashof(body) in boot and (D/'host30.py').as_posix() in boot,True)
    eq('one pinned launch',launcher.count('| & $exe -IB -X utf8 -c $boot'),1)
    eq('one supplied reference, no script arguments',('$args.Count -ne 0' in launcher,launcher.count('Get-Command python'),literals['RUNTIME'] in launcher),(True,1,True))
    eq('single bootstrap call',sum(n=="g['once']" for n,z in calls(bt)),1)
    def admin(i):
        p,pin=codes[i]
        b=(T/p).read_bytes()
        eq('same administrative file '+str(i),hashof(b)==pin,True)
        return b
    # Compare already supplied administrative syntax and links only. No admission, no clock, no current ID.
    a,b,c,ctl=[admin(i) for i in (8860,8861,8862,8863)]
    fixed=json.loads(b)
    permit=json.loads(a)
    eq('joint canonical match',a==wire(permit) and b==wire(fixed) and b==wire(permit['fixed']),True)
    eq('public external eight',c==wire([hashof(a),'WF241_EXISTING_AM28_C',1,literals['TX'],hashof(b),
                                        codes[36][1],codes[7502][1],literals['RUNTIME']]),True)
    lines=ctl.decode('utf-8-sig').splitlines()
    eq('pending before slot and record exit',('pending final order and handover' in lines[5],lines[6]=='rc=0'),(True,True))
    eq('only three control pins',all(hashof(k) in lines[i+2] for i,k in enumerate((a,b,c))),True)
    eq('bound status and fixed identity',
       fixed==dict(operator=literals['OP'],account='thsxw',host='10.4.42.241',job=literals['CHAIN'],kind='SUMMARY',
                   purpose=codes[3081][1],instance='WF241_EXISTING_AM28_C',n=1,once=literals['TX'],
                   base=literals['ORIGINAL'],reader=codes[8422][1],request=literals['REQUEST'],image=literals['IMAGE']),True)
    eq('external controls and full schema',
       permit==dict(issuer='01a278fd-4f4d-72d1-9018-7cd1f5bd5826',decision='ALLOW_ONCE',
                    directive='2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e',
                    original=codes[8191][1],fixed=fixed,path_ref='C3213',direct=codes[24][1],support=codes[23][1],
                    supervisor=codes[21][1],parent=codes[22][1],writer=codes[8416][1],handles=codes[20][1],
                    timeout=120,interpreter_flags=['-IB','-X','utf8'],runtime=literals['RUNTIME'],
                    transport_receipt=literals['TRANSPORT'],exclusive=True,unused=True,no_inflight=True,
                    unrevoked=True,downstream_release=False,protected_marks=['spent','closed'],
                    not_before_ns=literals['PERIOD'][0],until_ns=literals['PERIOD'][1]),True)
    del a,b,c,ctl,lines,permit,fixed
    eq('original source order',literals['ORDER'],(36,24,21,22,23,20,7502,7651))
    order=tuple(line.split('\t')[-1] for line in admin(7652).decode().splitlines()[1:])
    eq('eight unchanged sources',tuple(codes[i][1] for i in literals['ORDER'])==order,True)
    parts=tuple(zip('decision custody submission original_order active_script reader request image'.split(),
                    'decision custody submission order active reader request payload'.split()))
    wcalls=[k for f,k in calls(tree) if f=='caller.receive']
    eq('one transfer',len(wcalls),1)
    eq('eight mappings',tuple((k.arg,ast.unparse(k.value)) for k in wcalls[0].keywords),parts)
    ports=admin(8819).decode().splitlines()
    eq('eight match PORT_D','window30d.receive(*,'+','.join(k[0] for k in parts)+')' in ports[7],True)
    locks=[v for v in ast.walk(fn['_original']) if isinstance(v,ast.With)]
    eq('same-process prebinding covers transfer',len(locks)==1 and locks[0].lineno<wcalls[0].lineno<locks[0].end_lineno,True)
    eq('authority ordering',all(next(z.lineno for k,z in calls(fn['_original']) if k==a)<wcalls[0].lineno for a in ('parent._join','original.authorities','image')),True)
    # Only pure helpers, no compiled host entry, no request, no prior executable.
    names=['wire','need','sha','checked','pin','local_record','image','once']
    g=dict(sha256=sha256,re=re,json=json,datetime=datetime,_MUTEX=threading.Lock(),_SESSION=None,
           _HOLD=('HOLD',None,None))
    exec(compile(ast.Module(body=[fn[s] for s in names],type_ignores=[]),'<new-pure-helpers>','exec'),g)
    toy=SimpleNamespace(NS='fake',CHAIN='fictional',PURPOSE='private-toy')
    keeper=('A','B','fictional','private-toy','pin0','tx0','ref0',1,9)
    def local(k=keeper,proc=None):
        return g['local_record'](toy,k,(1,2,3),'test-principal',proc or [4,5],'test-exe','test-basis')
    payload,link=local()
    obj=json.loads(payload)
    eq('eight custody fields',link==(hashof(payload),'pin0','tx0','test-basis',(1,2,3),obj['root_leaf'],1,9),True)
    eq('only stable root component',bool(re.fullmatch('bound_[0-9a-f]{40}',obj['root_leaf'])),True)
    eq('other birth rejected by original pin',hashof(local(proc=[4,6])[0])==link[0],False)
    eq('other transaction cannot select other leaf',local(keeper[:5]+('tx1',)+keeper[6:])[1][5]==link[5],True)
    old=b'x\r\na\r\nz\r\n'
    delta=b'--- old\n+++ new\n@@ -2 +2 @@\n-a\n+b\n'
    w=b'unit'
    expected=b'unit\nx\nb\nz\n'
    g.update(ORIGINAL=hashof(old),PIN={8852:(None,hashof(delta)),8416:(None,hashof(w))},IMAGE=hashof(expected))
    eq('image assembly on text example',g['image'](old,delta,w)==expected,True)
    try:
        g['image'](old,delta,w+b'X')
        rejected=False
    except ValueError:
        rejected=True
    eq('one changed text rejected',rejected,True)
    seen=[]
    def dummy(ref):
        seen.append('called')
        return 'sample',('2000-01-01T00:00:00+00:00','2000-01-01T00:00:01+00:00',0,0),False
    g['_original']=dummy
    eq('unbound',g['once']()==g['_HOLD'] and not seen,True)
    g['_SESSION']=hashof(b'fictional in-memory reference')
    eq('one handoff even if no value',g['once']()[0::2],('sample',False))
    eq('reuse refused',g['once']()==g['_HOLD'] and seen==['called'],True)
    print('PASS NEW JOIN ONLY / NO EXECUTION OF BOUND ENTRY OR TRANSPORT')

if __name__=='__main__':
    with (D/'records/check_host.txt').open('x',encoding='utf8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
