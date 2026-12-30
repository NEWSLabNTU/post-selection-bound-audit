"""Exercise the new proof boundary only with self-generated objects. No existing station file."""
from pathlib import Path
import ast,json,hashlib,contextlib,sys,traceback,copy
W=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w:raise ValueError(k)
def enc(x,pretty=False):return (json.dumps(x,sort_keys=True,indent=1 if pretty else None,allow_nan=False)+'\n').encode()
def run(expected):
    p=W/'READ_EXISTING_G01.sh'
    raw=p.read_bytes()
    eq('review packet',sha(raw),expected)
    script=raw.decode().splitlines()
    eq('boundaries',[script[0].startswith('nvidia-smi '),script[-1]],[True,'END_EXISTING_GEO'])
    code='\n'.join(script[4:-1])
    ns={}
    # Parse all, do not dispatch the terminal station call. Test the exact validation function.
    unit=ast.parse(code)
    eq('driver',ast.unparse(unit.body[-1]),'sys.exit(existing_only())')
    unit.body.pop()
    exec(compile(unit,'<PC-memory-only>','exec'),ns,ns)
    c=copy.deepcopy(ns['BOUND'])
    original=Path('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_G01.sh').read_bytes()
    eq('request',sha(original),'dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086')
    eq('anchor',c['request'],sha(original))
    bundle=ast.literal_eval(original.decode().splitlines()[-3].split('=',1)[1])
    inner=ast.parse(bundle['neighbours28.py'][0])
    fields=lambda node:{k.arg for k in node.keywords}
    calls=[node for node in ast.walk(inner) if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='dict']
    def schema(field):
        found=[fields(node) for node in calls if field in fields(node)]
        eq('producer count '+field,len(found),1)
        return found[0]
    summary_schema=schema('worker_rc')
    part_schema=schema('flags')
    row_schema=schema('map_only')
    eq('G/F real omissions','orders_sha256' in summary_schema,False)
    assigned=[x for x in ast.walk(inner) if isinstance(x,ast.Subscript) and isinstance(x.value,ast.Name) and x.value.id=='doc'
              and isinstance(x.ctx,ast.Store) and isinstance(x.slice,ast.Constant) and x.slice.value=='facts']
    eq('geometry only facts',len(assigned),1)
    src=c['source']
    case=src['case']
    cmd=src['cmd']
    sample={'neighbours28.py':b'mock neighbour','diag_full_s06.py':b'mock precision',
            'gate':b'mock gate','ledger_program':b'mock ledger'}
    for name in bundle:src['sources'][name]=sha(sample[name])
    case.update(gate=sha(sample['gate']),model_program=sha(sample['ledger_program']))
    # Complete fixed cardinality, synthetic keys only.
    actions={'fake-%03d'%i:list(range(32)) for i in range(100)}
    spec=dict(actions=actions,orders={w+':'+str(q):[[2,1,3,4],[1,3,2,4],[1,2,4,3],[4,3,2,1]] for w in actions for q in actions[w]})
    sample['orders']=enc(dict(production=spec))
    sample['job']=enc(dict(seed=case['seed'],checkpoint_sha256=case['checkpoint'],windows_jsonl_sha256=case['inputs'],
        kind='ledger',mode='real',purpose='check',batch=1,order='natural',packing='certificate',gpu_uuid=c['gpu'],strict=False))
    for key in ('orders','job'):
        case[key]=sha(sample[key])
        cmd[cmd.index('--'+key+'-sha')+1]=case[key]
    sample['src']=enc(src)
    sample['exit']=enc(dict(stage='G01',rc=0,when=(c['begin']+c['child_end'])/2))
    part=[]
    for i in range(4):
        rows=[dict(window=w,q=q,order=j,tokens=9,rows_changed=0,rows_exact=0,rows_tied=0,
                   max_spread=0.0,map_only=0,boundary_ties=0,example=[]) for w in sorted(actions)[i::4] for q in actions[w] for j in range(4)]
        flags=dict(deterministic_algorithms=False,cudnn_deterministic=False,cudnn_benchmark=False,
                   matmul_precision='highest',device_name='NVIDIA GeForce RTX 4090',mode='real')
        part.append(dict(rows=rows,controls=[],flags=flags,peak_reserved=i))
        sample['part_%02d'%i]=enc(part[-1],True)
    merged=sorted((r for x in part for r in x['rows']),key=lambda r:(r['window'],r['q'],r['order']))
    sample['rows']=enc(merged,True)
    facts=dict(orders=12800,orders_changed=0,rows_changed=0,rows_exact_tie=0,rows_tied=0,rows_map_only=0,
               max_spread=0.0,actions=3200,actions_with_boundary_ties=0,windows_changed=0)
    result=dict(what='geometry',worker_rc=[0]*4,parts=4,rows=len(merged),controls=[],seconds=5.0,
        program_sha256=src['sources']['neighbours28.py'],rows_sha256=sha(sample['rows']),job_sha256=case['job'],
        peak_reserved=list(range(4)),labels_read=False,facts=facts)
    eq('observed G manifest vs producer',sorted(result),sorted(summary_schema|{'facts'}))
    eq('observed part vs producer',sorted(part[0]),sorted(part_schema))
    eq('observed row vs producer',sorted(merged[0]),sorted(row_schema))
    sample['summary']=enc(result,True)
    eq('input roles',sorted(sample),sorted(c['paths']))
    def run_one(label,delta,expect):
        payload={**sample,**delta}
        used=[]
        def get(name):
            if payload[name] is None:raise FileNotFoundError(name)
            used.append(name)
            return payload[name]
        try:
            v=ns['g_validate'](c,get)
            eq('read once',sorted(used),sorted(sample))
            parts=sha(enc([sha(sample['part_%02d'%i]) for i in range(4)]))
            link=sha(enc(dict(kind='G01_EXISTING_R2_V1',request=c['request'],record=c['record'],outer_rc=1,process_rc=0,
                    source=sha(sample['src']),process=sha(sample['exit']),rows=sha(sample['rows']),summary=sha(sample['summary']),parts=parts)))
            eq('outer remains failed',v==dict(stage='G01',status='existing_verified',outer_rc=1,process_rc=0,parts_pin=parts,link=link),True)
            status='verified_original_failure_preserved'
        except ns['ReconcileError'] as e:status=str(e)
        except FileNotFoundError:status='missing_worker'
        eq(label,status,expect)
    run_one('same',{},'verified_original_failure_preserved')
    cut=dict(result)
    del cut['job_sha256']
    run_one('omitted field',{'summary':enc(cut,True)},'summary_schema')
    r=part[0]['rows']
    run_one('wrong order',{'part_00':enc(dict(part[0],rows=[r[1],r[0],*r[2:]]),True)},'worker_sequence')
    wrong=copy.deepcopy(src)
    wrong['cmd'][cmd.index('--orders-sha')+1]='0'*64
    run_one('changed origin',{'src':enc(wrong)},'source_identity')
    run_one('missing worker',{'part_02':None},'missing_worker')
    run_one('duplicate',{'part_00':enc(dict(part[0],rows=[r[0],r[0],*r[2:]]),True)},'duplicate')
    run_one('late failure',{'exit':enc(dict(json.loads(sample['exit']),rc=1))},'process_exit')
    eq('unchanged',sha(p.read_bytes()),expected)
    print('PC only. No model, no input, no station call or original receipt created.')
if __name__=='__main__':
    with (W/'records/test_existing.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:run(sys.argv[1])
        except Exception:traceback.print_exc();sys.exit(1)
