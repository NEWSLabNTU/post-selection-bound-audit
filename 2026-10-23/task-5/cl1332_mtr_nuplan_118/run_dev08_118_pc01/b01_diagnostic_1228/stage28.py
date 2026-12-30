"""118 original channel. Only a single requested stage per shell. Never a scheduler."""
import hashlib,traceback
G=P/'score_gates_r2'
B10=P/'DEV08_CHECK27_A01/B01/b10_s08'
CASE='DEV08_CAUSE28'
def wd(stage):
    return P/(CASE+'_'+stage)
def checked(p,d):
    need(p.is_file() and not p.is_symlink(),'regular file')
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==d,'bound bytes')
    return b
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b),'short write')
        f.flush()
        os.fsync(f.fileno())
    d=hashlib.sha256(b).hexdigest()
    checked(p,d)
    return d
def record(p,x):
    return put(p,(json.dumps(x,sort_keys=True,allow_nan=False)+'\n').encode())
def wire(stage):
    return dict(group=CASE,seed=SEED,checkpoint=CK,job=JOB_SHA,model_program=CODE,orders=ORDERS,
                gate=GATE,inputs=WL,stamped_by=stage)
def parent(stage,pin,active):
    root=wd(stage)
    need(root.is_dir() and not root.is_symlink(),'parent root')
    x=json.loads(checked(root/'review.json',pin))
    allowed_parent(wire(stage),stage,x)
    need(doc(root/'process.exit.json')['rc']==0,'parent exit')
    d=root/'result'
    r=json.loads(checked(d/'ROWS.json',x['rows']))
    coverage(r,active)
    m=json.loads(checked(d/'SUMMARY.json',x['summary']))
    need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'parent inputs')
    return d,m,x
def metadata(stage):
    # Use bound admin header only for the two imports. No ledger shards.
    for p,d in ((JOB,JOB_SHA),(PROGRAM,CODE),(P/'payload/EVAL_08_118_GPU1.json',EVAL),
                (E/'payload/WEIGHTS_08_E40.json',WEIGHTS),(E/'payload/A1_DERIVED_FROM_06_SEED08.json',A1),
                (E/'tools/formal_model_118.py',BUILDER)):
        checked(p,d)
    job=doc(JOB)
    gpu_job(job)
    match(doc(E/'payload/WEIGHTS_08_E40.json'),epoch=40,weights_sha256=CK,run_id=RUN)
    code=json.loads(checked(N/'ledgers_4090_20261212/prod_formal_s08/HEADER.json',HEADER))['code']
    for rel in ('throughput/entry_tp.py','work/editor.py'):
        checked(E/'tree/label_free_entry'/rel,code[Path(rel).name])
    return job
def collect(w,stage,n,rc,active,parents,job,prog):
    d=w/'result'
    sp=d/'SUMMARY.json' if stage!='J01' else w/'judgment.json'
    m=doc(sp)
    state=outcome(stage,rc,m,n)
    need(m['program_sha256']==prog,'executed program')
    conclusion=dict(stage=stage,case=wire(stage),state=state,rc=rc,parents=parents,summary=digest(sp))
    if stage!='J01':
        rp=d/'ROWS.json'
        coverage(doc(rp),active)
        rows_sha=digest(rp)
        need(m['job_sha256']==JOB_SHA and m['orders_sha256']==ORDERS,'result identity')
        if stage=='D01':
            need(m['b10_detail_sha256']==DETAIL,'detail used')
            need(m['facts']['orders']==len(active) and m['facts']['controls']==100,'D support')
        else:
            need(m['rows']==len(active) and m['rows_sha256']==rows_sha,'N support')
        signature=None
        for i in range(n):
            part=doc(d/('part_%02d.json'%i))
            flags=part['flags']
            match(flags,matmul_precision='highest',device_name='NVIDIA GeForce RTX 4090',
                  deterministic_algorithms=bool(job['strict']),cudnn_benchmark=False,mode='real')
            if stage=='D01':
                audit=doc(d/('axis_%02d.json'%i))
                require_shape=tuple(tuple(v) for v in audit['dimensions'])
                signature=layer_signature(audit['layers'],require_shape,64,signature)
                need(audit['observations']==2*(len(part['rows'])+len(part['controls'])+len({(r['window'],r['q']) for r in part['rows']})),'observed forwards')
            if stage=='F01':
                need([c['precision'] for c in part['controls']]==[32,64],'control coverage')
        if stage=='D01':conclusion['dimensions']=signature
        if stage=='F01':need(len(m['controls'])==2*n,'control count')
        conclusion.update(rows=rows_sha,workers=n,worker_rc=m['worker_rc'])
    else:
        for tag,key in [('D01','cause'),('G01','geometry'),('F01','forward')]:
            need(m[key+'_sha256']==parents[tag]['rows'],'J inputs')
    return conclusion
def execute(stage,workers,required,owed,sources,parent_pins):
    w=wd(stage)
    need(not os.path.lexists(w) and P.resolve(strict=True)==P,'unused')
    readings=survey(stage!='J01')
    emit('PLAN',stage=stage,workers=workers,required=required,owed=owed)
    budget(*readings,required,owed)
    gate=checked(G/'gate_evidence_mtr.py',GATE)
    spec=json.loads(checked(G/'B10_ORDERS.json',ORDERS))['production']
    all_keys,active=keys(spec)
    need(len(active)==len(all_keys)==12800,'original informative coverage')
    need(set(parent_pins)=={'D01':set(),'G01':set(),'F01':{'G01'},'J01':{'D01','G01','F01'}}[stage],'dependency keys')
    prior={s:parent(s,pin,active) for s,pin in parent_pins.items()}
    if stage=='J01':
        need(prior['F01'][2]['parents']['G01']['proof']==parent_pins['G01'],'wrong geometry lineage')
    job=None
    if stage!='J01':job=metadata(stage)
    if stage=='D01':
        summary=json.loads(checked(B10/'SUMMARY.json',SUMMARY))
        match(summary,seed=SEED,status='over_line',job_sha256=JOB_SHA,orders_sha256=ORDERS,
              checkpoint_sha256=CK,detail_sha256=DETAIL,program_sha256=GATE,labels_read=False)
        coverage(json.loads(checked(B10/'DETAIL.json',DETAIL))['rows'],active,all_keys)
    w.mkdir(mode=0o700)
    put(w/'gate_evidence_mtr.py',gate)
    for name,(body,pin) in sources.items():
        need(put(w/name,body.encode('utf-8'))==pin,'source bytes')
    mode={'D01':'run','G01':'geometry','F01':'forward','J01':'judge'}[stage]
    prog='precision28.py' if stage=='D01' else 'neighbours28.py'
    cmd=[PY,'-B','-u',str(w/prog),mode]
    if stage!='J01':
        cmd += ['--program',str(PROGRAM),'--job',str(JOB),'--job-sha',JOB_SHA,'--orders',str(G/'B10_ORDERS.json'),
                '--orders-sha',ORDERS,'--helpers',str(w),'--out',str(w/'result'),'--workers',str(workers),'--limit','0']
        if stage=='D01':cmd += ['--b10',str(B10)]
    if stage in ('F01','J01'):cmd+=['--geometry',str(prior['G01'][0]/'ROWS.json')]
    if stage=='J01':
        cmd+=['--forward',str(prior['F01'][0]/'ROWS.json'),'--cause',str(prior['D01'][0]/'ROWS.json'),'--out',str(w/'judgment.json')]
    parents={s:dict(proof=parent_pins[s],rows=v[2]['rows'],summary=v[2]['summary']) for s,v in prior.items()}
    record(w/'source.json',dict(case=wire(stage),sources={k:v[1] for k,v in sources.items()},parents=parents,cmd=cmd))
    if stage!='J01':
        budget(*survey(),required,owed)
    emit('BEGIN',stage=stage)
    with (w/'stdout.local').open('xb') as out,(w/'stderr.local').open('xb') as err:
        rc=subprocess.run(cmd,env=environment(stage!='J01'),cwd=w,stdin=subprocess.DEVNULL,stdout=out,stderr=err).returncode
    record(w/'process.exit.json',dict(stage=stage,rc=rc,when=time.time()))
    emit('PROCESS_EXIT',stage=stage,rc=rc)
    if rc not in (0,3):raise ValueError('process')
    result=collect(w,stage,workers,rc,active,parents,job,sources[prog][1])
    proof=record(w/'review.json',result)
    emit('REVIEW',stage=stage,state=result['state'],proof=proof,rc=rc,workers=workers)
    return rc
def main28(stage,workers,required,owed,sources,parent_pins):
    rc=1
    try:
        rc=execute(stage,workers,required,owed,sources,parent_pins)
    except Exception as exc:
        emit('ENGINEERING_STOP',stage=stage,kind=type(exc).__name__,at=traceback.extract_tb(exc.__traceback__)[-1].lineno)
    emit('END_08_DIAG',stage=stage,rc=rc)
    return rc
