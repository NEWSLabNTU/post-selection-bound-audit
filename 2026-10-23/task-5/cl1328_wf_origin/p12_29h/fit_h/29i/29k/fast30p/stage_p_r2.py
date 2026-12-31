"""PC-only 30P variant of stage_k and wfmeter29k/build. No job or installer."""
from pathlib import Path
from hashlib import sha256
import sys

D = Path(__file__).resolve().parent
K = D.parent
T = K.parents[4]
SHELL = T/'cl_mainline_coord_resume_20261226/takeover/wfmeter29k'
FAST = T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p'
OLD_STAGE = '91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299'
OLD_RUNTIME = 'e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e'
OLD_WORKER = '74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577'
OLD_METER = '42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78'
FRONT = {'start.sh':'d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba',
         'status.sh':'9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a'}
WIDTH = 'P12_WORKERS'
POOL = FAST.parent/'efficiency_pool'
PROGRAMS = (
    (FAST/'paired_h.py','3f74cdeea97bf91c4df30066680a2e2eec1586626e920f1b6e8ba4ef1ba256fa'),
    (FAST/'parts_30p.py','96f49eab8a6d5aa3e13f3071b89914b647bf9dbc0711a824b2a31ad5a9f54415'),
    (POOL/'pool_parts.py','f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2'),
    (POOL/'paired_pool.py','bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1'),
    (SHELL.parent/'p12_exact_band_k/band_k.py','b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659'),
)


def sha(b):
    return sha256(b).hexdigest()


def read(p,digest):
    b=p.read_bytes()
    if sha(b)!=digest:
        raise ValueError(p.name)
    return b.decode('utf8')


def change(src,old,new):
    if src.count(old)!=1:
        raise ValueError(old)
    return src.replace(old,new)


def save(name,body):
    b=body.encode('utf8')
    if name.endswith('.py'):
        compile(b,name,'exec')
    p=D/name
    with p.open('xb') as f:
        f.write(b)
    if p.read_bytes()!=b:
        raise ValueError(name)
    print(name,len(b),sha(b))
    return p.relative_to(T).as_posix(),sha(b)


def original():
    stage=read(K/'WF_29K_STAGE.tsv',OLD_STAGE).splitlines()
    lines=read(K/'WF_29K_RUNTIME.tsv',OLD_RUNTIME).splitlines()
    rows=[r.split('\t') for r in stage[1:-1]]
    if (len(rows)!=31 or ['\t'.join(r[1:]) for r in rows]!=lines[1:] or
            stage[-1].split('\t')[1:]!=[(K/'WF_29K_RUNTIME.tsv').relative_to(T).as_posix(),OLD_RUNTIME]):
        raise ValueError('prior stage')
    return stage[0],lines[0],rows


def sources():
    # The original paired_h remains intact for its schedule and fixed-band checks.
    meter=read(K/'measured_wf_k.py',OLD_METER)
    worker=read(K/'worker_wf_k.py',OLD_WORKER)
    binding='''FAST = %r
for pair in FAST: source(pair)
# Keep the original paired_h for schedule(). spawn inherits the numerical paths.
sys.path[:0]=list(dict.fromkeys([str((ROOT/FAST[0][0]).parent.parent)]+
                               [str((ROOT/p).parent) for p,_ in FAST]))
from fast30p import paired_h as wf_parallel
source(FAST[0],wf_parallel)
for pair in FAST[1:]: source(pair,sys.modules[Path(pair[0]).stem])
# The external release pins bound30p in both copies of the worker's package check.
require(Path(sys.modules['bound30p'].__file__).resolve()==(ROOT/FAST[0][0]).with_name('bound30p.py'),'bound-origin')

''' % ([[p.relative_to(T).as_posix(),h] for p,h in PROGRAMS],)
    meter=change(meter,'def only_once(origin):',binding+'def only_once(origin):')
    meter=change(meter,'profile=link.paired_h.paired(src.cell,out.rows,ids)',
                        'profile=wf_parallel.paired(src.cell,out.rows,ids)')
    worker=change(worker,"'NUMEXPR_NUM_THREADS')",
                         "'NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS')")
    worker=change(worker,"    cur=Path.cwd()",
                  "    n=os.environ["+repr(WIDTH)+"]\n"
                  "    require(n.isascii() and n.isdecimal() and n==str(int(n)) and int(n)>0)\n"
                  "    cur=Path.cwd()")
    worker=change(worker,'len(codes)==31',
                  "len(codes)==37 and "+repr((FAST/'bound30p.py').relative_to(T).as_posix())+" in codes")
    worker=change(worker,'    owner=link.Owner((z,k,k.Keeper,s),take_verified,retain)',
                  '''    owner_read=link.Owner((z,k,k.Keeper,s),take_verified,retain)
    def owner(run):
        # C4513 already isolated stdout/stderr. Spawn before any source or meter thread.
        with s.meter.wf_parallel.prestart(workers=int(os.environ['P12_WORKERS'])):
            owner_read(run)''')
    worker=change(worker,"if __name__=='__main__':",
                  """if __name__=='__mp_main__':
    # Numerical children inherit neither the reader nor its audit hook under spawn.
    import parts_30p, owner_next_r2
    sys.addaudithook(owner_next_r2._audit)

if __name__=='__main__':""")
    return meter,worker


def package(bound,digest):
    head,scope,rows=original()
    meter,worker=sources()
    extra=[]
    for p,h in PROGRAMS+((bound,digest),):
        compile(read(p,h),p.name,'exec')
        rel=p.relative_to(T).as_posix()
        dest=(FAST/p.name).relative_to(T).as_posix() if p==bound else rel
        extra.append([rel,dest,h])
    for row in rows:
        if row[2]==OLD_METER:
            row[0],row[2]=(D/'measured_wf_p_r2.py').relative_to(T).as_posix(),sha(meter.encode())
            read(T/row[0],row[2])
        if row[2]==OLD_WORKER:
            row[0],row[2]=(D/'worker_wf_p.py').relative_to(T).as_posix(),sha(worker.encode())
            read(T/row[0],row[2])
    rows[-1:-1]=extra
    if len(set(r[1] for r in rows))!=len(rows):
        raise ValueError('runtime path')
    body=scope+'\n'+''.join(dst+'\t'+h+'\n' for src,dst,h in rows)
    src,h=save('WF_30P_RUNTIME.tsv',body)
    rows.append([src,(K/'WF_29K_RUNTIME.tsv').relative_to(T).as_posix(),h])
    save('WF_30P_STAGE.tsv',head+'\n'+''.join('\t'.join(r)+'\n' for r in rows))


def front(count):
    # Render only when the coordinator supplies the actual allocation. No default.
    if not count.isascii() or not count.isdecimal() or count!=str(int(count)) or int(count)<1:
        raise ValueError('workers')
    table=(D/'WF_30P_STAGE.tsv').read_bytes()
    rows=[r.split('\t') for r in table.decode('ascii').splitlines()[1:]]
    runtime=read(D/'WF_30P_RUNTIME.tsv',rows[-1][2]).splitlines()
    if [r[1:] for r in rows[:-1]]!=[r.split('\t') for r in runtime[1:]]:
        raise ValueError('deployment')
    read(D/'worker_wf_p.py',rows[-2][2])
    pins=(rows[-2][2],rows[-1][2],sha(table))
    for name,h in FRONT.items():
        src=read(SHELL/name,h)
        src=change(src,repr((OLD_WORKER,OLD_RUNTIME,OLD_STAGE)),repr(pins))
        src=change(src,'P12_WF_29K01','P12_WF_30P01')
        src=change(src,"ID='WF29K01'","ID='WF30P01'")
        src=change(src,'export OMP_NUM_THREADS=1','export '+WIDTH+'='+count+'\nexport OMP_NUM_THREADS=1')
        src=change(src,'[CMD,EXE,REL,ID,STAGE]','[CMD,EXE,REL,ID,STAGE,'+count+']')
        if name=='start.sh':
            src=change(src,'len(lines)==32','len(lines)=='+str(len(runtime)))
        compile(src.split("<<'WF_ADMIN'\n",1)[1].rsplit('\nWF_ADMIN',1)[0],name,'exec')
        save(name,src)


if __name__=='__main__':
    if sys.argv[1:]==['sources']:
        meter,worker=sources()
        save('measured_wf_p_r2.py',meter)
        read(D/'worker_wf_p.py',sha(worker.encode()))
    elif len(sys.argv)==4 and sys.argv[1]=='package':
        bound=T/sys.argv[2]
        if bound.name!='bound30p.py' or bound.resolve()!=bound or T not in bound.parents:
            raise ValueError('bound source')
        package(bound,sys.argv[3])
    elif len(sys.argv)==3 and sys.argv[1]=='front':
        front(sys.argv[2])
    else:
        raise SystemExit('stage_p_r2.py sources | package T5_RELATIVE_bound30p.py SHA256 | front WORKERS')
