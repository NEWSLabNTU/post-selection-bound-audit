"""Synthetic flags only. Never opens a real review or launches the script."""
from pathlib import Path
import ast,sys,hashlib,json,contextlib,traceback
W=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,expected):
    print(k,'observed',v,'expected',expected,flush=True)
    if v!=expected:raise ValueError(k)
def enc(v,pretty=False):
    return (json.dumps(v,indent=1 if pretty else None,sort_keys=True,allow_nan=False)+'\n').encode()
def test(pin):
    path=W/'READ_D01_FLAGS.sh'
    b=path.read_bytes()
    eq('tested script',sha(b),pin)
    lines=b.decode().splitlines()
    eq('shell',[lines[0].startswith('nvidia-smi '),lines[-1]],[True,'END_FLAGS'])
    mod=ast.parse('\n'.join(lines[4:-1]))
    eq('driver',ast.unparse(mod.body[-1]),'sys.exit(run())')
    mod.body.pop()
    ns={}
    exec(compile(mod,'<local-logic-only>','exec'),ns,ns)
    names=['review.json','result/SUMMARY.json']
    eq('bound reads',sorted(ast.literal_eval(x.args[0]) for x in ast.walk(mod)
       if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='get'),sorted(names))
    def example(fault):
        history=[]
        scope={'job':'fictional','orders':'fictional order'}
        c=dict(case=scope,program='fixture',detail='example',rc=3)
        rules=dict(D1=True,D2=False,D3=True,D4=True)
        m=dict(gate='B10_CAUSE',rules=rules,worker_rc=[0]*3,workers=3,parts=3,status='fail',program_sha256='fixture',
            labels_read=False,job_sha256=scope['job'],orders_sha256=scope['orders'],b10_detail_sha256=c['detail'])
        if fault=='native_bool':rules['D2']=0
        if fault=='status':m['status']='pass'
        if fault=='contradiction':rules['D2']=True
        if fault=='worker':m['worker_rc'][2]=1
        sm=enc(m,True)
        x=dict(stage='D01',case=scope,parents={},rc=3,workers=3,worker_rc=[0]*3,summary=sha(sm),state='criteria_stop')
        if fault=='summary_pin':x['summary']=sha(b'other parent')
        if fault=='original_exit':x['rc']=0
        rv=enc(x)
        c['proof']=sha(rv) if fault!='review_pin' else sha(b'other review')
        mem=dict(zip(names,[rv,sm]))
        def fetch(name):
            history.append(name)
            return mem[name]
        try:
            result=ns['check'](c,fetch)
        except ns['Reject'] as err:
            eq(fault,str(err),fault)
            return
        eq('only positive',fault,None)
        eq('one read per role',history,names)
        eq('synthetic unchanged projection',result==dict(stage='D01',status='verified_stop',rules=rules),True)
    for case in (None,'original_exit','review_pin','summary_pin','native_bool','status','contradiction','worker'):example(case)
    eq('unchanged',sha(path.read_bytes()),pin)
    print('Synthetic 1 positive and 7 expected denials. No original data, no host operation, no acceptance of scientific rules.')
if __name__=='__main__':
    with (W/'records/test_flags.txt').open('x',encoding='utf-8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:test(sys.argv[1])
        except Exception:traceback.print_exc();sys.exit(1)
