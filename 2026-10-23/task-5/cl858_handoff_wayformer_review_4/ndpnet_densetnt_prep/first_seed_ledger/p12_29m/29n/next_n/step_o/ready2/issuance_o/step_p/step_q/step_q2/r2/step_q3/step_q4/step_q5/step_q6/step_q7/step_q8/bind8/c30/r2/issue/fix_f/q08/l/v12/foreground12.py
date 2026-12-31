"""One foreground invocation. Never import from a working directory.
The original controller authenticates every byte of the envelope under the
live custody and debit lock before issue. No grant, discovery or retry here."""
import os,sys,json,stat,types,zlib,base64,time,resource,contextlib,pwd
from pathlib import Path
from hashlib import sha256
INDEX=('NDPNet','control-supervise','P12_ND_29Q12','P12_ND_29Q_AUDIT12',1)
BASE=Path('/home/thsxw/P12_ND_29O01')
WORK=BASE/'P12_ND_29Q12'
ATTEMPT=WORK/'foreground'
VIEW=WORK/'view.json'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def need(ok,k):
    if not ok:raise ValueError(k)
def h(b):return sha256(b).hexdigest()
def data(raw):
    def unique(items):
        obj=dict(items)
        need(len(items)==len(obj),'duplicate')
        return obj
    return json.loads(raw,object_pairs_hook=unique)
def unbox(x):
    if type(x) is dict:
        if set(x)=={'$bytes'}:return base64.b64decode(x['$bytes'],validate=True)
        if set(x)=={'$tuple'}:return tuple(unbox(y) for y in x['$tuple'])
        return {k:unbox(v) for k,v in x.items()}
    if type(x) is list:return list(map(unbox,x))
    return x
def require_index(i):
    need(set(i)=={'cell','purpose','attempt','domain','sequence'} and type(i['sequence']) is int and
         tuple(i[k] for k in ('cell','purpose','attempt','domain','sequence'))==INDEX,'index')
def write(path,b,mode):
    with os.fdopen(os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,mode),'wb') as f:
        need(f.write(b)==len(b),'short')
        f.flush()
        os.fsync(f.fileno())
    need(path.read_bytes()==b,'readback')
def load(key,raw,pin,path=None):
    need(h(raw)==pin,'source')
    m=types.ModuleType('_q6_'+key)
    m.__file__=str(path) if path else '<'+key+'>'
    exec(compile(raw,m.__file__,'exec',dont_inherit=True),vars(m))
    return m
def hold(stack,p):
    need(p.is_absolute() and p.resolve(strict=True)==p,'directory')
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    stack.callback(os.close,fd)
    need(os.path.samestat(os.fstat(fd),p.stat()),'identity')
    return str(p),fd
def budget(a,Q):
    now=time.time_ns()
    q=a['quote']
    Q.check_terms(q,a['terms'])
    need(q['admitted_ns']<=now<q['row'][4] and a['valid_from_ns']<=now<a['valid_until_ns'],'window')
    Q.validate(a['rows'],a['unit'])
    fs=os.statvfs(BASE)
    need(fs.f_frsize>0 and a['unit']==max(4096,fs.f_frsize),'unit')
    need(fs.f_bavail*fs.f_frsize>=max(192<<20,a['floor_bytes'])
         and fs.f_favail>=max(384,a['floor_nodes']),'remaining')
def scope(a,J):
    require_index(a['index'])
    listed=a['listed']
    need(listed['epoch']==a['epoch']==a['trust'][2] and listed['request_sha']==J.REQUEST,'scope')
    need(set(listed['files'])==set(listed['proofs'])==set(J.ROLES) and len(J.ROLES)==9,'roles')
    need(listed['reference_sha']==a['reference']['REF_SHA'] and
         listed['landing_sha']==a['locks']['landing']==a['landing_pin'],'admin')
    for r in J.ROLES:
        ev=listed['proofs'][r]
        need(ev['epoch']==a['epoch'] and ev['isolated_no_label'] is True and
             ev['sha256']==listed['files'][r]['sha256'],'whole')
        need(set(ev['embedded'])==({'source','receipt','readback'} if r.startswith('manifest/') else set())
             and all(v['isolated_no_label'] is True for v in ev['embedded'].values()),'embedded')
    return listed
def check_five(K,bill,a):
    names=K.slots(bill)
    fields=a['approved_fields']
    need(set(names.values())==set(fields) and len(fields)==5
         and set(a['pair'])==K.PAIR and set(a['derived'])==K.THREE,'five')
    for n,key in names.items():
        b=(a['pair'] if n in K.PAIR else a['derived'])[n]
        need(fields[key]==(h(b),len(b),len(b)),'approval')
    return names
def replace08(image,soft,prior,patch):
    need(set(image)==set(prior) and set(prior)<set(soft) and len(image)==55 and len(soft)==60,'software')
    need(len(patch)==24 and set(patch)=={k for k in soft if k not in prior or soft[k]!=prior[k]},'delta')
    need(all(h(b)==prior[k] for k,b in image.items()),'origin')
    updated={**image,**patch}
    need(all(h(b)==soft[k] for k,b in updated.items()),'revision')
    return updated
def environment08(env,S):
    required=('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE')
    need(not set(env)-S.ALLOWED_ENV-set(required) and not env['CUDA_VISIBLE_DEVICES'],'env')
    need(all(env.get(k)=='1' for k in required),'blas-init')
    for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
        need(env.get(k)=='1','thread')
def install08(F,outer,*,prior,patch,rows,sealed,committed_growth,approved_fields,approved_index,approved_trust):
    # The original install_once is restricted to the occupied Q06 installation.
    # Reuse its exact validators, pinned software image, overlay and exclusive writer.
    K,J=outer.unpack('kit'),outer.unpack('join')
    need(sealed['approval']==approved_fields and sealed['trust']==approved_trust
         and J.key(sealed['index'])==J.key(approved_index),'approved-fields')
    require_index(approved_index)
    locks,route,growth=K.verify(J,**sealed)
    sw=outer.load(outer.D/'software.py',outer.SOFT)
    need(sw['HOME']/sw['NEW']==F.BASE==BASE and F.ROOT==BASE/'t5' and
         WORK==BASE/'P12_ND_29Q12' and sealed['root']==str(WORK/'t5')
         and not os.path.lexists(WORK/'t5'),'target08')
    need(type(committed_growth) is tuple and len(committed_growth)==2 and
         all(type(x) is int and x>=v for x,v in zip(committed_growth,growth)),'growth')
    sw['confirm'](WORK,True)
    sw['confirm'](F.ROOT,True)
    soft,private=sw['split'](sealed['bill'])
    need(len(soft)==60 and len(private)==5 and set(private)==set(locks),'layout')
    need(len(prior)==55 and set(prior)<set(soft),'original')
    image={}
    dirs=set()
    for name,pin in prior.items():
        origin=F.ROOT/name
        for parent in origin.parents:
            if parent==F.ROOT:break
            if parent not in dirs:
                sw['confirm'](parent,True)
                dirs.add(parent)
        image[name]=F.readback(origin,prior[name])
    image=replace08(image,soft,prior,patch)
    need(len(dirs)+1==57 and all((F.ROOT/k).parent in dirs for k in soft),'dirs')
    unit=sealed['unit']
    need(unit==4096 and sum((len(v)+unit-1)//unit*unit for v in image.values())==540672,'size')
    # K.verify returns the full gross. U.reserve's extra excludes K's nine baseline inodes.
    up=lambda n:(n+unit-1)//unit*unit
    control=10002432+up(sealed['grant_cap'])+3*65536
    private_bytes=sum(up(cap) for _,_,cap in approved_fields.values())+5*unit
    need(rows==dict(other_control=(control,0,156,0),other_private=(private_bytes,0,5,0))
         and growth==committed_growth==(control+private_bytes,161),'increment')
    sw['write_new'](WORK/'t5',image)
    for name,pin in soft.items():
        need(F.readback(WORK/'t5'/name,pin)==image[name],'public-copy')
    extras=outer.overlay(sealed['derived'],sealed['pair'],locks,sealed['bill'])
    need(set(extras)=={'t5/'+key for key in private},'overlay')
    for key in private:
        need(key not in image and h(extras['t5/'+key])==locks[key],'private')
        dst=WORK/'t5'/key
        sw['confirm'](dst.parent,True)
        need(not os.path.lexists(dst),'occupied')
        image[key]=extras['t5/'+key]
    for key in private:
        write(WORK/'t5'/key,image[key],0o600)
    for name,pin in {**soft,**locks}.items():
        need(F.readback(WORK/'t5'/name,pin)==image[name],'verify-tree')
    return route

def side09(software,pins,previous,oldS,Y):
    # The transport excludes a duplicate. The original verified installation supplies the bytes.
    key='side/worker_q3.py'
    need(key not in software and set(pins)==set(software)|{key},'transport')
    need('worker_q3.py' in previous,'worker')
    worker=previous['worker_q3.py']
    need(type(worker) is bytes and h(worker)==oldS.GUARD==pins[key]==Y.PINS['worker_q3.py'],'worker-pin')
    side={k[5:]:b for k,b in software.items() if k.startswith('side/')}
    side['worker_q3.py']=worker
    return side

def run(a,software,pins):
    global _phase
    _phase='site'
    need(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode and __debug__
         and os.uname().nodename.split('.')[0]=='newslab-server-241'
         and os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
         and sys.executable==PY and resource.getrlimit(resource.RLIMIT_CORE)==(0,0)
         and os.sched_getaffinity(0)==set(range(16,22)),'site')
    _phase='index'
    require_index(a['index'])
    need(a['epoch']=='P12_ND_29Q12_E31A','epoch')
    def source(k):return load(k,software[k],pins[k])
    _phase='modules'
    R,H,N,I,Q,Y,F,O=[source(x) for x in ('port','first','pair','issuer','issue','side','phase','owner')]
    _phase='directory'
    need(BASE==Y.BASE==F.BASE and not os.path.lexists(WORK),'occupied')
    need(a['trust']==(str(VIEW),h(a['grant_bytes']),a['epoch']),'trust')
    _phase='side'
    oldY,oldF=source('old_side'),source('old_phase')
    oldS,previous=oldY.service(oldY.SIDE,a['side_receipt'])
    _phase='support'
    oldZ=oldF.fresh(previous['deploy_q2.py'],a['support_receipt'])
    oldsoft=oldF.verify(oldZ,oldF.TARGET)
    helper=load('original',oldsoft['outer.py'],oldF.OPIN)
    prior,priv=helper.unpack('software').split(software['old_bill'])
    patch={k[7:]:b for k,b in software.items() if k.startswith('change/')}
    side=side09(software,pins,previous,oldS,Y)
    soft={k[8:]:b for k,b in software.items() if k.startswith('support/')}
    Y.exact(side)
    need(side['worker_q3.py']==previous['worker_q3.py'] and Y.PINS==a['side_candidate'],'guard')
    Z=F.load(side['deploy_q2.py'],F.ZPIN,'deploy')
    need(F.expect(Z)==a['support_candidate'] and {k:h(b) for k,b in soft.items()}==F.expect(Z),'support-image')
    need(Y.SIDE.parent==F.TARGET.parent==WORK and a['observer']==str(Y.SIDE/'service_q3.py'),'binding')
    ph=F.TARGET/'parent'
    def parent(k,n):return load(k,soft['parent/'+n],Z.BUNDLE[n][1],ph/n)
    _phase='kit'
    K=parent('kit','kit_o.py')
    J=parent('join','join2.py')
    _phase='scope'
    listed=scope(a,J)
    bill,table,loader=(software[k] for k in ('bill','table','loader'))
    _phase='five'
    names=check_five(K,bill,a)
    need(a['parent_map']==J.shape(bill,table)[1],'parent')
    _phase='environment'
    environment08(os.environ,oldS)
    _phase='budget'
    budget(a,Q)
    with contextlib.ExitStack() as stack:
        chain={}
        def held(p):
            for node in (*reversed(p.parents),p):
                if node not in chain:chain[node]=hold(stack,node)
            return chain[p]
        _phase='base'
        held(BASE)
        _phase='receipt_parent'
        for role in ('reference','landing'):
            need(J.absolute(listed[role]) and J.pin(listed[role+'_sha']),'admin-scope')
            held(Path(listed[role]).parent)
        _phase='grant'
        g=I.parse(a['grant_bytes'])
        I.authorize(g,J.REQUEST,a['epoch'],time.time_ns())
        _phase='row'
        Q.row_scope(a['quote'],a['trust'],g)
        need(all(g[k]==listed[k] for k in ('reference','landing','reference_sha','landing_sha','proofs'))
             and a['observer']==listed['observer'] and J.absolute(a['observer']),'external')
        _phase='names'
        for role in J.ROLES:
            f=listed['files'][role]
            need(set(f)=={'path','sha256'} and J.absolute(f['path']) and
                 f['path']==a['paths'][role] and f['sha256']==g['files'][role]['sha256'],'approved')
        need(set(a['paths'])==set(J.ROLES),'paths')
        _phase='reference'
        ref=I.admin(listed['reference'],listed['reference_sha'])
        _phase='landing'
        landing=I.admin(listed['landing'],listed['landing_sha'])
        _phase='parents'
        parents={r:held(Path(listed['files'][r]['path']).parent) for r in J.ROLES}
        # Same authorized metadata syscall. Keep the raw stat separately from the witness.
        metadata={}
        def observe(folders,r,p):
            need(r not in metadata and p==a['paths'][r],'metadata')
            metadata[r]=H.held_stat(folders,r,p)
            return metadata[r]
        hooks=types.SimpleNamespace(project=H.project,held_stat=observe)
        _phase='evidence'
        witness=R.evidence(N,hooks,J,ref_blob=ref,landing_blob=landing,landing_pin=a['landing_pin'],
            reference=a['reference'],locks=a['locks'],listed=listed,parents=parents,epoch=a['epoch'])
        def identity(st):return [st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns]
        g=dict(g,observer=a['observer'],files={r:dict(g['files'][r],path=a['paths'][r],
               id=identity(metadata[r])) for r in J.ROLES})
        _phase='compare'
        H.compare(J,g,witness,a['terms'],a['epoch'],time.time_ns())
        _phase='work'
        WORK.mkdir(mode=0o700)
        Y.directory(WORK)
        hold(stack,WORK)
        placed=Y.place(WORK,side)
        need(placed==a['side_candidate'],'side-readback')
        S,actual=Y.service(Y.SIDE,placed)
        need(actual==side and S.GUARD==oldS.GUARD and S.ALLOWED_ENV==oldS.ALLOWED_ENV.union(('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE')) and S.startup_ok(os.environ),'guard')
        environment08(os.environ,S)
        placed2=F.place(Z,WORK,{k:soft['parent/'+k] for k in Z.BUNDLE},soft['outer.py'])
        actual2={k:v[1] for k,v in placed2.items()}
        need(actual2==a['support_candidate'],'support-readback')
        Z=F.fresh(actual['deploy_q2.py'],actual2)
        need(F.verify(Z,F.TARGET)==soft and S.DEPLOY==F.ZPIN and S.BILL==h(bill),'installed')
        for folder in (Y.SIDE,F.TARGET,ph):hold(stack,folder)
        K,J=parent('kit','kit_o.py'),parent('join','join2.py')
        need(set(priv)==set(K.slots(bill).values()),'slots')
        lib=WORK/'programs'
        _phase='programs'
        lib.mkdir(mode=0o700)
        Y.directory(lib)
        hold(stack,lib)
        def helper(k,name):
            p=lib/name
            Q.code(software[k],k)
            write(p,software[k],0o400)
            return load(k,p.read_bytes(),pins[k],p)
        _phase='helpers'
        U,P,M=helper('U','owner_q2.py'),helper('P','owner_p.py'),helper('M','control_joint.py')
        _phase='current'
        R.current(H,J,M,K,g=g,witness=witness,terms=a['terms'],trust=a['trust'],
            last_check_ns=time.time_ns(),grant_bytes=a['grant_bytes'],grant_cap=a['grant_cap'])
        _phase='authorize'
        I.authorize(I.parse(a['grant_bytes']),J.REQUEST,a['epoch'],time.time_ns())
        _phase='channels'
        O.ready(S,a['trust'],str(ATTEMPT),BASE)
        _phase='prefix'
        need(a['derived']['entry_n.py'].startswith(S.prefix(side['worker_q3.py'],a['trust'])),'prefix')
        _phase='pack'
        K.pack(J,bill,K.originals(loader),a['derived'],a['pair'],a['approved_fields'],a['issuer_pin'])
        shared=dict(bill=bill,table=table,root=str(WORK/'t5'),parent_map=a['parent_map'],index=a['index'],
            approved_fields=a['approved_fields'],trust=a['trust'],grant_bytes=a['grant_bytes'],grant_cap=a['grant_cap'])
        _phase='outer'
        outer=load('outer',soft['outer.py'],F.OPIN,F.TARGET/'outer.py')
        _phase='installation'
        args=Q.installation(U,P,K,J,outer_bytes=soft['outer.py'],loader=loader,derived=a['derived'],
            pair=a['pair'],issuer_pin=a['issuer_pin'],unit=a['unit'],rows=a['rows'],extra=a['extra'],**shared)
        _phase='before_view'
        budget(a,Q)
        _phase='view'
        write(VIEW,a['grant_bytes'],0o400)
        _phase='copy_install'
        entry_pair=install08(F,outer,prior=prior,patch=patch,rows=a['rows'],**args)
        _phase='verify'
        for key,(pin,size,cap) in a['approved_fields'].items():
            need(len(F.readback(WORK/'t5'/key,pin))==size==cap,'installed')
        _phase='execution'
        run_args=Q.execution(M,K,J,quote=a['quote'],terms=a['terms'],entry_pair=entry_pair,
            parent_home=str(ph),independent_pin=Z.BUNDLE[Z.LIVE][1],attempt=str(ATTEMPT),g=g,witness=witness,**shared)
        _phase='stable'
        for path,fd in chain.values():need(os.path.samestat(os.stat(path),os.fstat(fd)),'parent')
        _phase='before_start'
        budget(a,Q)
        _phase='supervise'
        receipt=S.start(**run_args)
        _phase='exit'
        need(receipt['terminal']=='ok' and receipt['worker_exit']==0,'exit')
        # Original parent already read back end.json and rejected any overrun.
        # The audit sink is now closed. No more opens in this interpreter.
        _phase='return'
        return dict(index=a['index'],report=receipt)

_phase='decode'
def failure08(exc):
    kind='Other'
    for allowed in (ValueError,RuntimeError,TypeError,KeyError,IndexError,AttributeError,NameError,AssertionError,PermissionError,FileNotFoundError,FileExistsError,OSError,TimeoutError,MemoryError,ImportError,ModuleNotFoundError,OverflowError,ZeroDivisionError,SystemExit,KeyboardInterrupt):
        if type(exc) is allowed:
            kind=allowed.__name__
            break
    phase=_phase if type(_phase) is str and _phase in ('decode', 'site', 'index', 'modules', 'directory', 'side', 'support', 'kit', 'scope', 'five', 'environment', 'budget', 'base', 'receipt_parent', 'grant', 'row', 'names', 'reference', 'landing', 'parents', 'evidence', 'compare', 'work', 'programs', 'helpers', 'current', 'authorize', 'channels', 'prefix', 'pack', 'outer', 'installation', 'before_view', 'view', 'copy_install', 'verify', 'execution', 'stable', 'before_start', 'supervise', 'exit', 'return', 'serialize') else 'unknown'
    return 'ND12_FAIL '+phase+' '+kind
