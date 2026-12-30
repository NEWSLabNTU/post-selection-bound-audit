"""Isolated synthetic J01 connectors. Never opens actual rows. No SSH or GPU."""
import ast,contextlib,copy,hashlib,io,json,os,subprocess,sys,traceback,types
from pathlib import Path,PurePosixPath
W=Path(__file__).resolve().parent
T=W.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,e):
    print(k,'observed',v,'expected',e,flush=True)
    if v!=e:raise ValueError(k)
def read(p,h):
    b=p.read_bytes()
    eq(p.name,sha(b),h)
    return b
def enc(x,pretty=False):return (json.dumps(x,sort_keys=True,indent=1 if pretty else None,allow_nan=False)+'\n').encode()
def refusal(name,fn,why):
    try:fn()
    except ValueError as e:got=str(e)
    else:got='accepted'
    eq(name,got,why)
def load_module(p,source):
    ns={'__file__':str(p),'__name__':'pc_synthetic'}
    exec(compile(source,str(p),'exec'),ns)
    return ns

class V(PurePosixPath):
    def resolve(self,strict=False):return self
    def is_dir(self):return self in V.dirs
    def is_symlink(self):return False
    def is_file(self):return self in V.data
    def read_bytes(self):
        V.reads.append(self)
        return V.data[self]
    def mkdir(self,mode):
        if mode!=0o700 or self in V.dirs:raise ValueError('unexpected root')
        V.dirs.add(self)
    def save(self,b):
        if self in V.data:raise ValueError('not exclusive')
        V.data[self]=b
        return sha(b)
    def open(self,mode):
        if mode!='xb' or self.name not in ('stdout.local','stderr.local'):raise ValueError('unexpected open')
        return io.BytesIO()

def load_candidate(req):
    tree=ast.parse('\n'.join(req.decode().splitlines()[4:-1]))
    invoke=tree.body.pop().value.args[0]
    tree.body=[n for n in tree.body if not (isinstance(n,ast.ImportFrom) and n.module=='pathlib')]
    ns={'Path':V}
    exec(compile(tree,'<PC synthetic J01>','exec'),ns)
    # Only substitute external values after independent checks on real administrative arguments.
    arg=invoke.args
    if not (invoke.func.id=='main28' and arg[4].id=='BUNDLE' and ast.literal_eval(arg[5])==ns['EXACT']):
        raise ValueError('terminal')
    ns['fixed']=tuple(ast.literal_eval(a) for a in arg[:4])
    return ns

def tables():
    spec=dict(actions={},orders={})
    geo=[];drows=[];frows=[]
    value=dict(max_m=0.,top1_same=True,top1_max_m=0.,top1_mean_m=0.,kept_same=True,kept_max_m=0.,prob=0.)
    for i in range(100):
        w='stub%03d'%i
        spec['actions'][w]=list(range(32))
        for q in spec['actions'][w]:
            spec['orders']['%s:%d'%(w,q)]=[[3,2,1],[2,1,3],[3,1,2],[2,3,1]]
            for j in range(4):
                row=dict(window=w,q=q,order=j)
                changed=int(j==1)
                geo.append(dict(row,rows_changed=changed,rows_tied=changed,rows_exact=0,tokens=6,
                                boundary_ties=1,map_only=0,max_spread=0.,example=[]))
                drows.append(dict(row,gap64_m=0.002 if changed else 0.,top1_same64=True,kept_same64=True))
                frow=dict(row)
                frow['32']=value.copy()
                if changed:frow.update({'32f':value.copy(),'64f':value.copy()})
                frows.append(frow)
    return enc(dict(production=spec)),geo,drows,frows

def inputs(ns,gate,case):
    V.data={};V.dirs=set();V.reads=[]
    orders,grows,drows,fr=tables()
    ctl=[dict(precision=p,same=True,wrong_m=0.003) for p in [32,64]*3]
    if case=='N1':grows[1]['rows_tied']=0
    if case=='N2':drows[0]['gap64_m']=0.002
    if case=='N3':fr[1]['64f']['max_m']=0.01
    if case=='N4':ctl[0]['wrong_m']=0.001
    if case=='missing-control':ctl.pop()
    if case=='invalid-control':ctl[0]['same']=1
    if case=='no-negative':ctl[1].pop('wrong_m')
    if case=='missing-forced':fr[1].pop('64f')
    if case=='duplicate':drows[1]['order']=0
    if case=='missing':fr.pop()
    if case=='changed-key':grows[-1]['window']='outside'
    ns['ORDERS']=(ns['G']/'B10_ORDERS.json').save(orders)
    (ns['G']/'gate_evidence_mtr.py').save(gate)
    wd=ns['wd']
    roots={stage:wd(stage) for stage in ['G01','D01','F01']}
    V.dirs.update(roots.values())
    q=ns['BOUND']
    q['source']['case']['orders']=ns['ORDERS']
    com=q['source']['cmd']
    com[com.index('--orders-sha')+1]=ns['ORDERS']
    ns['PRECISION']['case']['orders']=ns['ORDERS']
    ns['G_PARTS']=sha(b'PC fake parts')
    program=ns['F_BUNDLE']['neighbours28.py']
    def done(tag,rc,when):return enc(dict(stage=tag,rc=rc,when=when))
    def result(tag,rows,m):
        r=enc(rows,True)
        if tag!='D01':m['rows_sha256']=sha(r)
        s=enc(m,True)
        root=wd(tag)/'result'
        (root/'ROWS.json').save(r)
        (root/'SUMMARY.json').save(s)
        return r,s
    def info(kind,n):
        return dict(what=kind,worker_rc=[0]*n,parts=n,rows=12800,seconds=1,
                    program_sha256=program,job_sha256=ns['JOB_SHA'],labels_read=False,peak_reserved=[1]*n)
    gs=enc(q['source'])
    ge=done('G01',0,q['begin'])
    (wd('G01')/'source.json').save(gs)
    (wd('G01')/'process.exit.json').save(ge)
    gr,gm=result('G01',grows,dict(info('geometry',4),controls=[],facts={}))
    gl=sha(enc(dict(kind='G01_EXISTING_R2_V1',request=q['request'],record=q['record'],outer_rc=1,
              process_rc=0,source=sha(gs),process=sha(ge),rows=sha(gr),summary=sha(gm),parts=ns['G_PARTS'])))
    if case=='wrong-G':gl=sha(b'not this geometry')
    fp=dict(G01=dict(proof=gl,rows=sha(gr),summary=sha(gm)))
    if case=='wrong-pair':fp['G01']['summary']=sha(b'other geometry')
    fs=enc(ns['f_source'](fp))
    fe=done('F01',3 if case=='F-exit' else 0,ns['INTERVAL']['F01'][0])
    (wd('F01')/'source.json').save(fs)
    (wd('F01')/'process.exit.json').save(fe)
    frb,fmb=result('F01',fr,dict(info('forward',3),controls=ctl))
    f=dict(case=ns['wire']('F01'),parents=fp,stage='F01',rc=0,state='checked',source_pin=sha(fs),
           exit_pin=sha(fe),order_pin=ns['ORDERS'],workers=3,worker_rc=[0]*3,rows=sha(frb),summary=sha(fmb))
    if case=='F-review':f['state']='criteria_stop'
    fpin=(wd('F01')/'review.json').save(enc(f))
    de=done('D01',0 if case=='D-exit' else 3,ns['INTERVAL']['D01'][0])
    (wd('D01')/'process.exit.json').save(de)
    rules=dict(D1=True,D2=False,D3=False,D4=True)
    if case=='D-rules':rules['D3']=True
    dr,dm=result('D01',drows[::-1],dict(gate='B10_CAUSE',status='fail',rules=rules,
        facts=dict(orders=12800,controls=100),workers=3,worker_rc=[0]*3,parts=3,labels_read=False,
        program_sha256=ns['D_PROGRAM'],b10_detail_sha256=ns['DETAIL'],orders_sha256=ns['ORDERS'],job_sha256=ns['JOB_SHA']))
    d=dict(case=ns['wire']('D01'),parents={},stage='D01',state='criteria_stop',rc=3,workers=3,
           worker_rc=[0]*3,rows=sha(dr),summary=sha(dm),dimensions=[[1,64,8]])
    if case=='D-seed':d['case']['seed']-=1
    if case=='D-worker':d['worker_rc'][2]=1
    if case=='D-stop':d['rc']=0
    dpin=(wd('D01')/'review.json').save(enc(d))
    ns['PRECISION']['proof']=dpin
    ns['EXACT']=dict(D01=dpin,G01=gl,F01=fpin)
    if case=='wrong-proof':V.data[wd('D01')/'review.json']+=b' '
    return dict(ns['EXACT'])

def windows_judgment_to_virtual_posix(raw):
    # Synthetic child text writer only. Never applied to any received file.
    if not raw.endswith(b'\r\n'):
        raise ValueError('missing_windows_terminator')
    fields=raw.split(b'\r\n')
    if any(b'\r' in field or b'\n' in field for field in fields):
        raise ValueError('isolated_or_mixed')
    virtual=b'\n'.join(fields)
    if virtual.replace(b'\n',b'\r\n')!=raw:
        raise ValueError('not_reversible')
    return virtual

def run_case(req,gate,bridge,case,negative,pc):
    ns=load_candidate(req)
    pins=inputs(ns,gate,case)
    why=[];calls=[];before=set(V.data)
    def capture(fn):
        def observe(ok,reason):
            if not ok:why.append(reason)
            return fn(ok,reason)
        return observe
    ns['need']=capture(ns['need'])
    ns['g_need']=capture(ns['g_need'])
    def resources(card):
        if card is not False:raise ValueError('GPU requested')
        host,space=2**31,[40000000000,500000000000]
        ns['emit']('RESOURCES',host='newslab-118-server',python='synthetic',packages={'numpy':'stub','torch':'stub'},
                   devices=[1,2],free_B=space,host_B=host,gpu1_mib=None)
        return None,host,space
    def cpu(cmd,env,cwd,input,stdout,stderr):
        calls.append('one')
        if calls!=['one'] or cmd!=[ns['PY'],'-IB','-u','-c',bridge.decode()] or env['CUDA_VISIBLE_DEVICES']!='':
            raise ValueError('unexpected invocation')
        if cwd!=ns['wd']('J01'):raise ValueError('unexpected output')
        base=W/'records'/('synthetic_posix_'+case)
        base.mkdir()
        local=dict(os.environ,CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
        # Use the saved byte-identical child and a PC scratch directory, never the shell or any remote path.
        proc=subprocess.run([sys.executable,'-IB','-u',str(W/'bridge28.py')],input=input,env=local,cwd=base,
                            stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        for n,b in [('stdout.txt',proc.stdout),('stderr.txt',proc.stderr)]:
            with (base/n).open('xb') as capture_out:capture_out.write(b)
        if proc.returncode in (0,3):
            (cwd/'judgment.json').save(windows_judgment_to_virtual_posix((base/'judgment.json').read_bytes()))
        return proc
    ns.update(g_read=lambda p:p.read_bytes(),put=lambda p,b:p.save(b),survey=resources,
              subprocess=types.SimpleNamespace(run=cpu),
              os=types.SimpleNamespace(environ={},path=types.SimpleNamespace(lexists=lambda p:p in V.dirs)))
    if case=='wrong-consumption':
        old=ns['packet']
        def swap(g,c,prior,parents):
            copy_prior=dict(prior)
            copy_prior['F01']=(*prior['F01'][:5],prior['G01'][5])
            return old(g,c,copy_prior,parents)
        ns['packet']=swap
    capture_out=io.StringIO()
    with contextlib.redirect_stdout(capture_out):
        rc=ns['main28'](*ns['fixed'],ns['BUNDLE'],pins)
    output=capture_out.getvalue()
    w=ns['wd']('J01')
    if negative:
        eq(case,[rc,why,len(calls),w in V.dirs,set(V.data)==before,'ENGINEERING_STOP ' in output,'REVIEW ' in output],
           [1,[negative],0,False,True,True,False])
        return
    fail=case!='clean'
    eq(case+' call/rc',[why,len(calls),rc],[[],1,3 if fail else 0])
    eq(case+' parent reads',set(V.reads)==(before|{w/'judgment.json'}) and len(V.reads)==len(before)+2 and
       V.reads.count(ns['wd']('F01')/'result/SUMMARY.json')==2,True)
    got=json.loads(V.data[w/'judgment.json'])
    answer={name:name!=case for name in ('N1','N2','N3','N4')}
    eq(case+' original judge',[got['status'],got['rules']],['fail' if fail else 'pass',answer])
    eq(case+' same review',json.loads(V.data[w/'review.json'])['rules'],answer)
    body='\n'.join(['PC_START 2000-01-01T00:00:00+08:00','SCRIPT '+str(pc['REQUEST']),
       'SCRIPT_SHA256 '+sha(req),'--- remote output ---','1',output,'--- end ---','SSH_EXIT '+str(rc),
       'PC_END 2000-01-01T00:00:01+08:00'])+'\n'
    state='criteria_stop' if fail else 'checked'
    eq(case+' PC result',pc['check'](body.encode(),sha(req),int(fail)),(state,answer))
    if case=='clean':
        def bad_review(tag,key,value,why):
            lines=body.splitlines()
            index,=[i for i,line in enumerate(lines) if line.startswith('REVIEW ')]
            item=json.loads(lines[index].split(' ',1)[1])
            item[key]=value
            lines[index]='REVIEW '+json.dumps(item,sort_keys=True)
            refusal(tag,lambda:pc['check'](('\n'.join(lines)+'\n').encode(),sha(req),0),why)
        bad_review('integer N2','rules',dict(answer,N2=1),'native N1-N4')
        bad_review('review exit','rc',3,'S08.EXIT')
        bad_review('bit changed','rules',dict(answer,N3=False),'S08.EXIT')
        # No child here. One substituted already-framed parent byte must be rejected before either import.
        bridge_ns=load_module(W/'bridge28.py',bridge)
        payload=enc([sha(b'x')]*6)+(1).to_bytes(8,'big')+b'y'+((1).to_bytes(8,'big')+b'x')*5
        refusal('stdin mutation',lambda:bridge_ns['read_inputs'](io.BytesIO(payload)),'bound CPU input')
def main():
    files=['test28_posix.py','bridge28.py','join28.py','receive28.py','PLAN_J01_PC28.txt','PENDING_J01.sh']
    pins=sys.argv[1:]
    eq('expected local pins',len(pins),len(files))
    blobs={k:read(W/k,h) for k,h in zip(files,pins)}
    pc=load_module(W/'receive28.py',blobs['receive28.py'])
    req=blobs['PENDING_J01.sh']
    pc['config'](req)
    ns=load_candidate(req)
    eq('bridge bytes',ns['BRIDGE'].encode()==blobs['bridge28.py'],True)
    gate=read(T/'cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py','15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5')
    eq('gate bytes',sha(gate),ns['GATE'])
    print('Local synthetic CPU only. Site, process, path and resource checks replaced in memory. Child uses saved PC byte-identical bridge.')
    for tag in ('clean','N1','N2','N3','N4'):
        run_case(req,gate,blobs['bridge28.py'],tag,None,pc)
    cases={'D-seed':'precision_case','D-exit':'process_exit_D01','D-worker':'precision_review',
           'D-stop':'precision_review','D-rules':'precision_rules','wrong-proof':'file_digest',
           'wrong-G':'g_link','wrong-pair':'f_lineage','F-exit':'process_exit_F01','F-review':'parent state',
           'missing-control':'f_control_sequence','invalid-control':'control_types','no-negative':'f_control_fields',
           'missing-forced':'f_branches','duplicate':'repeated key','missing':'coverage','changed-key':'coverage',
           'wrong-consumption':'consumed_bytes'}
    for tag,reason in cases.items():run_case(req,gate,blobs['bridge28.py'],tag,reason,pc)
    for k,h in zip(files,pins):eq('unchanged '+k,sha((W/k).read_bytes()),h)
    print('PC_SYNTHETIC_ONLY PASS. 5 judge/exit cases,',len(cases),'pre-judge refusals, 1 stream and 3 receipt refusals. No real judgment.')
if __name__=='__main__':
    with (W/'records/test28_posix.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
