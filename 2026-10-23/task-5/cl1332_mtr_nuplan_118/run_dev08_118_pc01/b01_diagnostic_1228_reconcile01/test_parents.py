"""Only the revised PC parent boundaries. Synthetic in-memory documents. Never start a child."""
import ast,contextlib,copy,hashlib,io,json,sys,traceback
from pathlib import Path,PurePosixPath
W=Path(__file__).resolve().parent
def eq(label,value,expected):
    print(label,'observed',value,'expected',expected,flush=True)
    if value!=expected:raise ValueError(label)
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(obj,pretty=False):return (json.dumps(obj,sort_keys=True,indent=1 if pretty else None,allow_nan=False)+'\n').encode()
def get(path,pin):
    b=(W/path).read_bytes()
    eq(path,sha(b),pin)
    return b
def denied(tag,reason,fn):
    try:fn()
    except Exception as exc:
        eq(tag,str(exc),reason)
        return
    raise ValueError('accepted: '+tag)
def load(text,stage):
    unit=ast.parse('\n'.join(text.decode().splitlines()[4:-1]))
    eq('terminal '+stage,ast.unparse(unit.body[-1]).startswith("sys.exit(main28('"+stage+"'"),True)
    unit.body.pop()
    unit.body=[n for n in unit.body if not (isinstance(n,ast.ImportFrom) and n.module=='pathlib')]
    ns={'Path':V}
    exec(compile(unit,'<in-memory>','exec'),ns,ns)
    ns['g_read']=lambda p:p.read_bytes()
    return ns
class V(PurePosixPath):
    files={}
    def is_dir(self):return any(p.parent==self for p in self.files)
    def is_symlink(self):return False
    def is_file(self):return self in self.files
    def read_bytes(self):return self.files[self]
    def open(self,mode):
        if mode!='rb':raise ValueError('no writes')
        return io.BytesIO(self.read_bytes())
    def save(self,b):
        self.files[self]=b
        return sha(b)
def main(fsha,jsha):
    tpl=get('LINKED_F01.sh.in',fsha)
    tj=get('LINKED_J01.sh.in',jsha)
    binder=get('receipt_bind_F01.py','104a22aa1f0fd77e79265937881422ef1b70f49832dbfe3a63c66edac17a9bc7')
    pc={'__file__':str(W/'receipt_bind_F01.py'),'__name__':'pc_only'}
    exec(compile(binder,'<binder>','exec'),pc,pc)
    ns=load(tpl,'F01')
    q=ns['BOUND']
    sw=q['source']['sources']
    inner=ast.parse(ns['BUNDLE']['neighbours28.py'][0])
    run=next(n for n in inner.body if isinstance(n,ast.FunctionDef) and n.name=='run')
    real_fields=next(sorted(k.arg for k in call.keywords) for call in ast.walk(run) if isinstance(call,ast.Call) and any(k.arg=='worker_rc' for k in call.keywords))
    spec={'actions':{},'orders':{}}
    plan=[[],[],[]]
    geo=[]
    quiet,changed={},{}
    for i in range(100):
        w='test_%03d'%i
        spec['actions'][w]=list(range(31,-1,-1))
        for act in spec['actions'][w]:
            spec['orders']['%s:%d'%(w,act)]=[[3,2,1],[2,1,3],[3,1,2],[2,3,1]]
            for j in range(4):
                row=dict(window=w,q=act,order=j)
                geom=dict(row,rows_changed=int(j==2),tokens=10,rows_exact=0,rows_tied=0,max_spread=0.,
                          map_only=0,boundary_ties=0,example=[])
                geo.append(geom)
                m=dict(max_m=0.,top1_same=True,top1_max_m=0.,top1_mean_m=0.,kept_same=True,kept_max_m=0.,prob=0.)
                row['32']=m
                if j==2:row.update({'32f':m,'64f':m})
                plan[i%3].append(row)
    key=lambda r:(r['window'],r['q'],r['order'])
    active=set(map(key,geo))
    geo.sort(key=key)
    source=enc(q['source'])
    ge=enc(dict(stage='G01',rc=0,when=q['begin']))
    gr=enc(geo,True)
    gm=enc(dict(what='geometry',worker_rc=[0]*4,parts=4,rows=len(geo),controls=[],seconds=1,
         program_sha256=sw['neighbours28.py'],rows_sha256=sha(gr),job_sha256=ns['JOB_SHA'],
         peak_reserved=[1]*4,labels_read=False,facts={}),True)
    parts=sha(b'synthetic parts')
    gl=sha(enc(dict(kind='G01_EXISTING_R2_V1',request=q['request'],record=q['record'],outer_rc=1,process_rc=0,
        source=sha(source),process=sha(ge),rows=sha(gr),summary=sha(gm),parts=parts)))
    response=dict(link=gl,stage='G01',parts_pin=parts,outer_rc=1,process_rc=0,status='existing_verified')
    synthetic=('\n'.join(['PC_START 2000-01-01T00:00:00+08:00','SCRIPT '+str(W/'READ_EXISTING_G01.sh'),
          'SCRIPT_SHA256 '+pc['QPIN'],'--- remote output ---','1','G01_RECONCILE '+json.dumps(response,sort_keys=True),'',
          '--- end ---','SSH_EXIT 0','PC_END 2000-01-01T00:00:01+08:00'])+'\n').encode()
    verified=pc['validate'](synthetic,0)
    ns=load(pc['fill'](tpl,verified),'F01')
    for k,b in [('src',source),('exit',ge),('rows',gr),('summary',gm)]:V(q['paths'][k]).save(b)
    parent=ns['parent']('G01',gl,active)
    eq('G proof without review',parent[2],dict(rows=sha(gr),summary=sha(gm)))
    f=ns['wd']('F01')
    d=f/'result'
    geo_ref={'G01':dict(proof=gl,rows=sha(gr),summary=sha(gm))}
    # Derive from the actual independent geometry command. Only the named F role, mode, workers and input differ.
    cmd=[a.replace('_G01/','_F01/').replace('_G01','_F01') for a in q['source']['cmd']]
    cmd[4]='forward'
    cmd[cmd.index('--workers')+1]='3'
    cmd+=['--geometry',q['paths']['rows']]
    fs=enc(dict(case=ns['wire']('F01'),cmd=cmd,parents=geo_ref,sources=sw))
    fe=enc(dict(stage='F01',rc=0,when=10.0))
    (f/'source.json').save(fs)
    (f/'process.exit.json').save(fe)
    ctl=[dict(precision=p,same=True,wrong_m=0.1) for p in (32,64)]
    flags=dict(matmul_precision='highest',device_name='NVIDIA GeForce RTX 4090',mode='real',
        deterministic_algorithms=True,cudnn_benchmark=False,cudnn_deterministic=True)
    fp=[dict(rows=r,controls=ctl,peak_reserved=1,flags=flags) for r in plan]
    for i,part in enumerate(fp):(d/('part_%02d.json'%i)).save(enc(part,True))
    fr=sorted(sum(plan,[]),key=key)
    frb=enc(fr,True)
    (d/'ROWS.json').save(frb)
    fm=dict(what='forward',worker_rc=[0]*3,parts=3,rows=len(fr),controls=3*ctl,seconds=1.,
        program_sha256=sw['neighbours28.py'],rows_sha256=sha(frb),job_sha256=ns['JOB_SHA'],peak_reserved=[1]*3,labels_read=False)
    eq('actual F producer fields',sorted(fm),real_fields)
    fmb=enc(fm,True)
    (d/'SUMMARY.json').save(fmb)
    out=ns['collect'](f,'F01',3,0,active,geo_ref,{'strict':True},sw['neighbours28.py'],spec,{'G01':parent})
    eq('F real manifest without synthetic orders key',[out['state'],out['source_pin']==sha(fs),out['order_pin']==ns['ORDERS'],
        out['exit_pin']==sha(fe),out['parents']==geo_ref],['checked',True,True,True,True])
    fx=(f/'review.json').save(enc(out))
    j=load(tj.replace(b'@G01_PARTS@',parts.encode()),'J01')
    jf=j['parent']('F01',fx,active)
    jg=j['parent']('G01',gl,active)
    j['tied_parents']({'G01':jg,'F01':jf},{'G01':gl})
    eq('J verifies exact F and G parents',jf[2]==out and jg[2]==parent[2],True)
    meta=lambda src=fs,end=fe,summary=fmb:j['f_identity'](geo_ref,src,end,summary,frb,active)
    denied('omit source field','f_manifest',lambda:meta(summary=enc({k:v for k,v in fm.items() if k!='job_sha256'},True)))
    s=copy.deepcopy(cmd)
    s[s.index('--orders-sha')+1]=sha(b'wrong')
    denied('replace source','f_origin',lambda:meta(src=enc(dict(json.loads(fs),cmd=s))))
    denied('post-work failure','f_exit',lambda:meta(end=enc(dict(json.loads(fe),rc=1))))
    denied('wrong G proof','g_link',lambda:j['parent']('G01',sha(b'wrong G'),active))
    denied('different lineage','f_lineage',lambda:j['tied_parents']({'G01':jg,'F01':jf},{'G01':sha(b'wrong G')}))
    plans=j['g_support'](spec,(100,32,4),3)
    check=lambda x:j['f_partitions'](x,plans,geo,fm,fr)
    denied('missing worker','f_parts',lambda:check(fp[:-1]))
    mod=lambda r:[dict(fp[0],rows=r)]+fp[1:]
    seq=plan[0]
    denied('wrong order','f_partition_sequence',lambda:check(mod([seq[1],seq[0]]+seq[2:])))
    denied('duplicate','f_duplicate',lambda:check(mod([seq[0]]+seq[:-1])))
    denied('missing forced branch','f_branches',lambda:check(mod(seq[:2]+[{k:v for k,v in seq[2].items() if k!='64f'}]+seq[3:])))
    eq('templates unchanged',[sha((W/k).read_bytes()) for k in ('LINKED_F01.sh.in','LINKED_J01.sh.in')],[fsha,jsha])
    print('PC only. Synthetic G-to-F and F/G-to-J, 9 expected denials. No real D, J decision, model, input, transport or job.')
if __name__=='__main__':
    with (W/'records/test_parents.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main(*sys.argv[1:])
        except Exception:traceback.print_exc();sys.exit(1)
