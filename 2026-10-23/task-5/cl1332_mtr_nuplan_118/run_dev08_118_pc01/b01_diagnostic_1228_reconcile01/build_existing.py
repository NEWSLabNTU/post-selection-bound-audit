"""Generate a PC review candidate, using only the already issued G01 and its existing local receipt."""
from pathlib import Path, PurePosixPath
import ast,hashlib,contextlib,json,re,sys,traceback
W=Path(__file__).resolve().parent
G=Path('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_G01.sh')
R=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01.txt')
GPIN='dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086'
RPIN='7e4a8b1ef4c4ce33570541de482da94dedb62f91afef5f626f0820c9236db00b'
KPIN='93969403e9e976b1279306e8600330b012b82610ee28194272fc845cfbcbc221'
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w:raise ValueError(k)
def read(p,d):
    b=p.read_bytes()
    eq(p.name,sha(b),d)
    return b
def put(p,b):
    with (W/p).open('xb') as f:f.write(b)
    eq(p,sha((W/p).read_bytes()),sha(b))
def derive():
    body=read(G,GPIN).decode().splitlines()
    events=read(R,RPIN).decode().splitlines()
    eq('script',events[2],'SCRIPT_SHA256 '+GPIN)
    eq('process, stop and end',[v.split()[0] for v in events[8:12]],['BEGIN','PROCESS_EXIT','ENGINEERING_STOP','END_08_DIAG'])
    begin,proc,stop,end=[json.loads(l.split(' ',1)[1]) for l in events[8:12]]
    eq('preserved',[x['stage'] for x in (begin,proc,stop,end)],['G01']*4)
    eq('old failure',[proc['rc'],stop['at'],stop['kind'],end['rc'],events[-2]],[0,194,'KeyError',1,'SSH_EXIT 1'])
    tree=ast.parse('\n'.join(body[4:-1]))
    values={}
    for node in tree.body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
            if isinstance(node.value,(ast.Constant,ast.Dict)) and node.targets[0].id!='HDR':
                values[node.targets[0].id]=ast.literal_eval(node.value)
    arg=tree.body[-1].value.args[0].args
    eq('mode and workers',[ast.literal_eval(arg[k]) for k in (0,1,5)],['G01',4,{}])
    bundle=values['BUNDLE']
    eq('software',sorted(bundle),['diag_full_s06.py','neighbours28.py'])
    for name,(s,d) in bundle.items():eq('bundle '+name,sha(s.encode()),d)
    inner=bundle['neighbours28.py'][0]
    functions={n.name:n for n in ast.parse(inner).body if isinstance(n,ast.FunctionDef)}
    facts=ast.get_source_segment(inner,functions['geometry_facts'])
    fields={n.arg for n in ast.walk(functions['run']) if isinstance(n,ast.keyword)}
    eq('real manifest order field','orders_sha256' in fields,False)
    eq('original order guard',"spec['orders']['%s:%d' % (wid, q)] == G.orders_for(k)" in inner,True)
    prefix=PurePosixPath('/home/thsxw/mtr_eval_118_20261212/prod_r1')
    root=prefix/(values['CASE']+'_G01')
    job=prefix/'jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json'
    ledger=prefix/'tools/ledger_4090_s08_pc.py'
    orders=prefix/'score_gates_r2/B10_ORDERS.json'
    eq('declared root',values['CASE'],'DEV08_CAUSE28_R2')
    for line in ["JOB=P/'jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json'","PROGRAM=P/'tools/ledger_4090_s08_pc.py'",
                 "G=P/'score_gates_r2'","P=E/'prod_r1'","E=Path('/home/thsxw/mtr_eval_118_20261212')"]:
        eq('request path declaration '+line.split('=')[0],body.count(line),1)
    case=dict(group=values['CASE'],seed=values['SEED'],checkpoint=values['CK'],job=values['JOB_SHA'],
              model_program=values['CODE'],orders=values['ORDERS'],gate=values['GATE'],inputs=values['WL'],stamped_by='G01')
    cmd=[values['PY'],'-B','-u',str(root/'neighbours28.py'),'geometry','--program',str(ledger),'--job',str(job),
         '--job-sha',case['job'],'--orders',str(orders),'--orders-sha',case['orders'],'--helpers',str(root),
         '--out',str(root/'result'),'--workers','4','--limit','0']
    paths={'src':root/'source.json','exit':root/'process.exit.json','summary':root/'result/SUMMARY.json',
           'rows':root/'result/ROWS.json','job':job,'ledger_program':ledger,'orders':orders,'gate':root/'gate_evidence_mtr.py'}
    for name in bundle:paths[name]=root/name
    for i in range(4):paths['part_%02d'%i]=root/('result/part_%02d.json'%i)
    return dict(request=GPIN,record=RPIN,gpu=values['GPU'],python=values['PY'],begin=begin['when'],child_end=proc['when'],
        paths={k:str(p) for k,p in paths.items()},
        source=dict(case=case,sources={name:v[1] for name,v in bundle.items()},parents={},cmd=cmd)),facts
END="""
def existing_only():
    try:
        g_need(socket.gethostname()=='newslab-118-server' and sys.executable==BOUND['python'],'machine')
        result=g_validate(BOUND,lambda key:g_read(BOUND['paths'][key]))
    except Exception as exc:
        print('G01_STOP',str(exc) if isinstance(exc,ReconcileError) else type(exc).__name__,flush=True)
        return 1
    print('G01_RECONCILE',json.dumps(result,sort_keys=True,allow_nan=False),flush=True)
    return 0
sys.exit(existing_only())
"""
def main():
    c,facts=derive()
    k=read(W/'existing_g01.py',KPIN).decode()
    text=k+'\n'+facts+'\nBOUND='+repr(c)+'\n'+END
    compile(text,'<read-only>','exec')
    shell=('nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?\nset -eu\numask 077\nexec '+
           c['python']+" -IBS -X utf8 - <<'END_EXISTING_GEO'\n"+text+'END_EXISTING_GEO\n')
    eq('allowlist',len(c['paths']),14)
    put('READ_EXISTING_G01.sh',shell.encode())
    eq('old request unchanged',sha(G.read_bytes()),GPIN)
    eq('old record unchanged',sha(R.read_bytes()),RPIN)
if __name__=='__main__':
    with (W/'records/build_existing.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
