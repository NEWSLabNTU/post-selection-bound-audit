"""One supervised visit. The live entry requires separate review of both byte pins and resources."""
from pathlib import Path
import sys,types,contextlib,io,datetime,hashlib,json,os,threading,time,re,math,subprocess
HERE=Path(__file__).resolve()
HOME=HERE.parent
CONTRACT_PIN='f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b'
CONFIG=HOME/'contract_resource.json'
REQUEST=HOME/'one_visit_resource.sh'
SEEDS=[20261006,20261007,20261008]
MAIN='c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b'
HELD='3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb'
ZERO='0'*64
def need(ok,reason):
    if not ok:raise ValueError(reason)
def sha(data):return hashlib.sha256(data).hexdigest()
def valid(x):return type(x) is str and re.fullmatch('[a-f0-9]{64}',x) is not None
def numbers(x):return all(type(t) in (float,int) and math.isfinite(t) for t in x)
def wire(x):return json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
def checked(p,h):
    b=p.read_bytes()
    need(sha(b)==h,'pin')
    return b
def load_module(path,pin):
    obj=types.ModuleType(path.stem)
    obj.__file__=str(path)
    exec(compile(checked(path,pin),str(path),'exec'),obj.__dict__)
    return obj
def components():
    c=json.loads(checked(CONFIG,CONTRACT_PIN))
    pc=load_module(HOME/'accepted_pc.py',c['receiver_base'])
    need(pc.WP==c['script'] and pc.RP==c['reference'],'port-identity')
    pc.TARGET=pc.PRIVATE/'mtr_womd_sc_resume_1227'
    checked(REQUEST,c['request'])
    return pc,load_module(pc.WRAPPER,pc.WP),c

def write(f,b):
    need(f.write(b)==len(b),'short')
    f.flush()
    os.fsync(f.fileno())
def seal(pc,name,obj):
    b=wire(obj)+b'\n'
    p=pc.TARGET/name
    pc.inspect(pc.PRIVATE,pc.TARGET)
    with p.open('xb') as f:
        pc.inspect(p)
        write(f,b)
    pc.inspect(pc.PRIVATE,pc.TARGET,p)
    need(p.read_bytes()==b,'readback')
    return sha(b)
class Original:
    def __init__(self,p):
        self.path=p
        self.done=False
    def write_bytes(self,b):
        # Original wrapper callback, after real return. Confirm the incrementally saved bytes.
        need(not self.done and self.path.read_bytes()==b,'stream')
        self.done=True
        return len(b)
def prove(job,phase,c):
    need(set(job)=={'pid','started','ended','rc','program','input','output','stderr'}
         and all(type(job[k]) is int for k in ['pid','started','ended','rc']),'worker-proof')
    need(job['pid']>0 and 0<job['started']<=job['ended'] and job['rc']==0
         and job['stderr']==sha(b'') and job['program']==c['programs'][phase]
         and valid(job['input']) and valid(job['output']) and job['output']!=sha(b''),'worker-exit')

def accept_first(x,c,policy):
    need(set(x)=={'row','files','index','order','reference','main','holds','statistics'}
         and x['main']==policy['main'] and x['holds']==policy['listing']
         and x['reference']==c['reference'] and all(valid(x[k]) for k in ('index','order','statistics')),'identity')
    a=x['files']
    need(len(a)==len(dict(a))==25 and all(valid(d) for _,d in a)
         and a[15][1]==policy['main'] and a[15][0].endswith('/joint/a01/MTR_F_MAIN_PRIVATE.tsv'),'members')
    for i,s in enumerate(SEEDS):
        for j,key in enumerate(('F_statistics','F_acted','F_product')):
            path=a[16+3*i+j][0]
            need(('/records_%d/'%s) in path and path.endswith('/'+key),'member-order')
    r=x['row']
    need(set(r)=={'support','contrast','n','unit','point','ordinary95','verified_W2_cells','same_route_W2','source'}
         and (r['contrast'],r['support'],r['unit'],r['n'])==('S|F0-CG|F0','all','mm',policy['n'])
         and r['same_route_W2'] is True and r['verified_W2_cells']==12 and len(r['ordinary95'])==2
         and numbers([r['point'],*r['ordinary95']]) and r['ordinary95'][0]<=r['ordinary95'][1],'first-row')
    need([e['seed'] for e in r['source']]==SEEDS,'seeds')
    for e in r['source']:
        need(valid(e['operand']) and e['offset']>0 and e['length']==8*r['n']
             and type(e['cg_closed']) is int and 0<=e['cg_closed']<=r['n']
             and e['identity'] in ('first-acceptance-only','first-acceptance+closed')
             and (e['cg_closed'] or e['identity']=='first-acceptance-only'),'source')
    return r

def projection(msg,first):
    x=msg['payload']
    need(set(x)=={'tables','extra'} and x['extra']==[first['files'][15][0].rsplit('/',1)[0]+
                         '/MTR_F_STATISTICS_PRIVATE.json',first['statistics']],'tail-link')
    t=x['tables']
    need(set(t)=={'H','unit','n_replaceable','native_share_all','by_support','missing','donor'}
         and t['unit']=='mm' and set(t['donor'])==set(t['by_support'])=={'all','own'}
         and t['H']['joint95'] is None and [i['seed'] for i in t['H']['seed']]==SEEDS,'targets')
    r=first['row']
    pair=t['by_support']['all']['pairs']['CG|F0']
    need(pair['point']==r['point'] and pair['ordinary95']==r['ordinary95'],'first-link')
    rows={}
    for name,n in (('all',r['n']),('own',t['n_replaceable'])):
        line=t['donor'][name]
        z=t['by_support'][name]
        need(z['n']==n,'mass')
        if n<=4:
            need(z==line=={'n':n},'small')
            rows[name]=line
            continue
        need(z['coverage'] in (0,len(z['comparison_order'])) and set(z['comparison_order'])==set(z['pairs'])
             and line['paired']['n']==n and line['independent_Sdonor']=='not_evidenced'
             and line['independent_S']==('matched_original_point' if name=='all' else 'not_evidenced'),'support')
        # The two single-arm audit totals stay exclusively in the custody stream.
        rows[name]=line['paired']
    return dict(t,donor=rows)

class Receiver:
    def __init__(self,pc,c,policy,emit):
        self.pc,self.c,self.policy,self.emit=pc,c,policy,emit
        self.pending=b''
        self.previous=ZERO
        self.step=0
        self.first=self.last=None
        self.failed=None
        self.rc=None
        self.late=False
        self.launched=False
    def receive(self,b):
        if self.failed:return
        self.pending+=b
        while self.pending:
            need(self.step<2,'extra')
            head,sep,rest=self.pending.partition(b'\n')
            if not sep:
                need(len(head)<100,'head')
                return
            m=re.fullmatch(rb'SC27 ([1-9][0-9]{0,6}) ([0-9a-f]{64})',head)
            need(m,'magic')
            size=int(m[1])
            if len(rest)<size+1:return
            frame=self.pending[:len(head)+size+2]
            self.pending=rest[size+1:]
            body=rest[:size]
            need(rest[size:size+1]==b'\n' and sha(body).encode()==m[2],'frame')
            x=json.loads(body)
            phase=('first','tail')[self.step]
            need(wire(x)==body and set(x)=={'version','kind','contract','release','previous','process','payload'}
                 and x['version']==1 and x['release']==self.c['release'] and x['contract']==self.c['contract']
                 and x['previous']==self.previous,'binding')
            need(x['kind']==phase,'stage')
            prove(x['process'],phase,self.c)
            if not self.step:
                row=accept_first(x['payload'],self.c,self.policy)
                pc=self.pc
                pc.inspect(pc.PRIVATE,pc.TARGET,pc.TARGET/'stdout.txt',pc.TARGET/'stderr.txt')
                need((pc.TARGET/'stdout.txt').read_bytes()[:len(frame)]==frame and not self.late
                     and (pc.TARGET/'stderr.txt').stat().st_size==0,'prefix')
                self.first=x
                self.fp=seal(pc,'first.json',row)
                self.receipt=seal(pc,'first.proof.json',dict(ticket=self.ticket,request=self.c['request'],
                     port=self.c['script'],receiver=sha(HERE.read_bytes()),contract=x['contract'],release=x['release'],
                     process=x['process'],frame=sha(frame),length=len(frame),member=self.fp,
                     custody={k:v for k,v in x['payload'].items() if k!='row'}))
                self.emit('first',self.ticket,self.fp,self.receipt)
            else:
                need(x['process']['started']>=self.first['process']['ended'],'sequence')
                self.table=projection(x,self.first['payload'])
                self.last=x
            self.previous=sha(frame)
            self.step+=1
    def run(self,cmd,*,input,stdin,capture_output,timeout):
        pc=self.pc
        need(not self.launched and stdin is None and capture_output and timeout==600
             and input==checked(REQUEST,self.c['request']) and cmd==['ssh','-o','BatchMode=yes','-o',
             'StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ServerAliveInterval=15',
             '-o','ServerAliveCountMax=4','thsxw@'+pc.HOST,'bash --noprofile --norc -s'],'route')
        d=self.route.ticket.location
        need((d/'request.txt').read_bytes().replace(b'\r\n',b'\n')==input,'request')
        self.ticket=d.name
        self.launched=True
        p=self.spawn(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,shell=False)
        def drain(pipe,file,main=False):
            with pipe:
                while True:
                    b=pipe.read1(65536)
                    if not b:return
                    try:
                        write(file,b)
                        if main:self.receive(b)
                    except BaseException as e:
                        if not self.failed:self.failed=str(e) if type(e) is ValueError else 'local'
        def submit():
            try:
                with p.stdin:p.stdin.write(input)
            except BaseException:
                self.failed='stdin'
        threads=[threading.Thread(target=drain,args=(p.stdout,self.fout,True)),
                 threading.Thread(target=drain,args=(p.stderr,self.ferr)),threading.Thread(target=submit)]
        for th in threads:th.start()
        try:self.rc=p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            self.late=True
            self.emit('overdue',self.ticket)
            self.rc=p.wait()
        for th in threads:th.join()
        return subprocess.CompletedProcess(cmd,self.rc,*[(pc.TARGET/x).read_bytes() for x in ('stdout.txt','stderr.txt')])

    def execute(self,w,spawn):
        pc=self.pc
        self.spawn=spawn
        pc.inspect(pc.PRIVATE)
        pc.TARGET.mkdir()
        pc.inspect(pc.PRIVATE,pc.TARGET)
        paths=[pc.TARGET/name for name in ('stdout.txt','stderr.txt')]
        with paths[0].open('xb') as self.fout,paths[1].open('xb') as self.ferr:
            pc.inspect(pc.PRIVATE,pc.TARGET,*paths)
            streams={p.name:Original(p) for p in paths}
            self.route=w.LOG=pc.Route(pc.PUBLIC,streams)
            w.subprocess=types.SimpleNamespace(run=self.run,DEVNULL=subprocess.DEVNULL,
                                               TimeoutExpired=subprocess.TimeoutExpired)
            old=sys.argv
            echo,err=io.StringIO(),io.StringIO()
            try:
                sys.argv=[str(pc.WRAPPER),pc.HOST,'--script',str(REQUEST),'--timeout','600']
                with contextlib.redirect_stdout(echo),contextlib.redirect_stderr(err):
                    rc=w.main()
            finally:sys.argv=old
            need(rc==0 and self.route.ticket and all(s.done for s in streams.values()),'port')
        audit=self.route.ticket.location
        meta=(audit/'meta.json').read_bytes()
        m=json.loads(meta)
        n=m['n']
        need(type(n) is int and n>0 and audit==pc.PUBLIC/('%04d_%s'%(n,pc.HOST)) and
             m['host']==pc.HOST and m['request_sha256']==self.c['request'] and m['rc']==self.rc and
             datetime.datetime.fromisoformat(m['start'])<=datetime.datetime.fromisoformat(m['end']),'ticket')
        checked(pc.WRAPPER,pc.WP)
        checked(CONFIG,CONTRACT_PIN)
        need((audit/'request.txt').read_bytes().replace(b'\r\n',b'\n')==checked(REQUEST,self.c['request']),'script')
        pc.inspect(pc.PRIVATE,pc.TARGET,*paths)
        so,se=checked(paths[0],m['stdout_sha256']),checked(paths[1],m['stderr_sha256'])
        need(echo.getvalue()==so.decode('utf8','replace')+'\n[ssh_log] #%d host=%s rc=%s\n'%(n,pc.HOST,self.rc)
             and err.getvalue()==se.decode('utf8','replace')[-4000:],'echo')
        log=dict(ticket=self.ticket,wrapper_rc=rc,metadata=sha(meta),ssh_rc=self.rc,overdue=self.late,
                 raw=[sha(so),sha(se)],first=getattr(self,'receipt',None),verified_frames=self.step)
        if self.failed or self.pending or self.step!=2 or se or self.rc!=0 or self.late:
            pin=seal(pc,'stopped.json',log)
            self.emit('stopped',self.ticket,self.rc,sha(meta),pin)
            return 1
        checked(pc.TARGET/'first.proof.json',self.receipt)
        checked(pc.TARGET/'first.json',self.fp)
        pin=seal(pc,'tail.json',self.table)
        proof=seal(pc,'complete.json',dict(log,tail=pin,frame=self.previous,
                      process=self.last['process'],extra=self.last['payload']['extra']))
        self.emit('complete',self.ticket,self.rc,sha(meta),pin,proof)
        return 0

def live():
    need(len(sys.argv)==4 and sys.argv[1]=='--approved-once','approval')
    checked(HERE,sys.argv[2])
    pc,w,c=components()
    need(pc.ROOT==Path(r'D:\Codex\2026-10-23\task-5')==Path.cwd() and sys.flags.isolated
         and sys.dont_write_bytecode and sys.argv[3]==c['request'],'context')
    checked(pc.REF,pc.RP)
    report=sys.stdout
    r=Receiver(pc,c,dict(n=5858,main=MAIN,listing=HELD),lambda *x:print(*x,file=report,flush=True))
    status=r.execute(w,subprocess.Popen)
    checked(HERE,sys.argv[2])
    return status
if __name__=='__main__':
    try:rc=live()
    except BaseException:
        print('STOP. Keep the ticket and original streams. No retry.',file=sys.stderr)
        rc=1
    sys.exit(rc)
