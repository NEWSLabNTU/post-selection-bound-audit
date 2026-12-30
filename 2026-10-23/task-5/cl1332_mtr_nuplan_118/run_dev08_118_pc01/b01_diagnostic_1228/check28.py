"""PC: parse only original code. Test our connector with generated inert observations."""
import ast,hashlib,contextlib,re,sys,traceback
from pathlib import Path
W=Path(__file__).resolve().parent
def observe(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want:raise AssertionError(label)
def need(ok,why):
    if not ok:raise ValueError(why)
def denied(label,call,reason):
    try:call()
    except ValueError as e:got=str(e)
    else:got='not rejected'
    observe(label,got,reason)
def sha(b):return hashlib.sha256(b).hexdigest()
def run():
    src=(W/'checks28.py').read_bytes()
    observe('new pure checks',sha(src),'3bd7e30b206a57a7f35198637b7d5947f3cf508e0cce59b7c2174b0d610c006d')
    ns={'need':need}
    exec(compile(src,'checks28.py','exec'),ns)
    spec={'actions':{'example':[0]},'orders':{'example:0':[[1,2],[2,1]]}}
    keys={('example',0,0),('example',0,1)}
    active={('example',0,1)}
    observe('active',ns['keys'](spec,(1,1,2)),(keys,active))
    skip=dict(window='example',q=0,order=0,informative=False)
    hit=dict(window='example',q=0,order=1,informative=True)
    observe('original split',ns['coverage']([hit,skip],active,keys),None)
    observe('effective rows',ns['coverage']([hit],active),None)
    denied('wrong order',lambda:ns['coverage']([skip],active),'coverage')
    denied('duplicate',lambda:ns['coverage']([hit,hit],active),'repeated key')
    dims=((1,64,7),(1,64,7))
    observe('aligned',ns['layer_signature'](2,dims,64,dims),dims)
    denied('lost layer',lambda:ns['layer_signature'](2,dims[:1],64,dims),'layer/query count')
    denied('query axis',lambda:ns['layer_signature'](2,((1,63,7),dims[1]),64,dims),'layer dimensions')
    observe('remaining',ns['budget'](15,10,[30,40],[10,10,30,40],[5,0,0,0]),None)
    denied('unseen commitment',lambda:ns['budget'](15,10,[30,40],[10,10,30,40],[6,0,0,0]),'resources')
    p=dict(stage='G01',state='checked',rc=0,case='mock')
    observe('parent',ns['allowed_parent']('mock','G01',p),None)
    denied('wrong parent',lambda:ns['allowed_parent']('mock','G01',dict(p,case='other')),'parent scope')
    denied('failed parent',lambda:ns['allowed_parent']('mock','G01',dict(p,state='criteria_stop')),'parent state')
    for stage,n in [('D01',3),('G01',4),('F01',3),('J01',0)]:
        m=dict(labels_read=False,worker_rc=[0]*n,parts=n,status='pass',
               what='geometry' if stage=='G01' else 'forward',
               rules={('D' if stage=='D01' else 'N')+str(k):True for k in range(1,5)})
        observe('accept '+stage,ns['outcome'](stage,0,m,n),'checked')
        if n:denied('worker '+stage,lambda:ns['outcome'](stage,0,dict(m,parts=n-1),n),'worker or part failure')
        if stage in ('D01','J01'):
            denied('false pass '+stage,lambda:ns['outcome'](stage,3,m,n),'verdict')
            m['rules'][next(iter(m['rules']))]=False
            observe('rule stop '+stage,ns['outcome'](stage,3,dict(m,status='fail'),n),'criteria_stop')
    build=(W/'make28.py').read_bytes()
    observe('builder',sha(build),'7439e78b8f6c1fb14ed03e711f76368cb382be14d2be78d12123d5339c9bd9b2')
    node=ast.parse(build)
    files=next(ast.literal_eval(x.value) for x in node.body if isinstance(x,ast.Assign) and x.targets[0].id=='FILES')
    def original(k):
        b=Path(files[k][0]).read_bytes()
        observe(k,sha(b),files[k][1])
        return b.decode('utf-8-sig').replace('\r\n','\n')
    deny=next(ast.literal_eval(x.value.args[0]) for x in ast.parse(original('C2042')).body if isinstance(x,ast.Assign) and x.targets[0].id=='DENY')
    def judges(s):return [ast.dump(x) for x in ast.parse(s).body if isinstance(x,ast.FunctionDef) and x.name=='judge']
    for stage in ('ENV','D01','G01','F01','J01'):
        name='ENV_118_08.sh' if stage=='ENV' else 'REQ_'+stage+('.sh.in' if stage in ('F01','J01') else '.sh')
        raw=(W/name).read_bytes()
        s=raw.decode().replace('\r\n','\n')
        observe(name+' transport',s.startswith('nvidia-smi') and re.search(deny,s) is None,True)
        p=s.splitlines()
        marker=p[3].split("<<'")[1][:-1]
        observe(name+' end',p[-1],marker)
        code='\n'.join(p[4:-1])
        tree=ast.parse(code)
        compile(tree,name,'exec')
        print('candidate',name,sha(raw),'wire',sha(s.encode()))
        if stage=='ENV':continue
        call=tree.body[-1].value.args[0]
        observe('stage',ast.literal_eval(call.args[0]),stage)
        observe('parents '+stage,sorted(ast.literal_eval(call.args[-1])),{'D01':[],'G01':[],'F01':['G01'],'J01':['D01','F01','G01']}[stage])
        bundle=next(ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign) and x.targets[0].id=='BUNDLE')
        for k,(s,h) in bundle.items():
            observe(stage+' '+k,sha(s.encode()),h)
            compile(s,k,'exec')
        before=original('C2920' if stage=='D01' else 'C2922')
        after=bundle['precision28.py' if stage=='D01' else 'neighbours28.py'][0]
        observe('same judge '+stage,len(judges(before))==1 and judges(before)==judges(after),True)
        observe('explicit order '+stage,"spec['orders']['%s:%d' % (wid, q)] == G.orders_for(k)" in after,True)
    print('PC only, no station, process or scientific code run')
if __name__=='__main__':
    with (W/'records/check28.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:run()
        except Exception:traceback.print_exc();sys.exit(1)
