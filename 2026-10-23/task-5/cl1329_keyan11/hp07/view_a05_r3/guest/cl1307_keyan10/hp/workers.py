"""Linux CPU children; socketpair control frames are fixed length, no object deserialization."""
import hp07_fd
import hashlib,os,sys,signal,socket,stat,time
from pathlib import Path
from contextlib import contextmanager
from types import SimpleNamespace
from cl1306_keyan10.auto.core.transport import exact
from .receipt import RUN,SEEDS,put,wire,need
from .ledger import Counter,pin,GRANT
def h(b):return hashlib.sha256(b).digest()
def snap(pid,seed,data,control,root,tree,domain):
    p=Path('/proc')/str(pid)
    for i,x in (data,control):need(os.readlink(p/'fd'/str(i))==x)
    st=(p/'stat').read_text().rsplit(')',1)[-1].split()
    need(st[0]!='Z' and int(st[1])==os.getpid() and p.stat().st_uid==os.getuid())
    need((p/'exe').resolve()==Path(sys.executable).resolve())
    return dict(host=socket.gethostname(),boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
        birth=int(st[19]),pid=pid,uid=p.stat().st_uid,seed=seed,grant=GRANT,channel=(data,control),
        executable=str((p/'exe').resolve()),runtime=sys.version,loaded_tree=tree,private_domain=domain)
def link(sock):return (sock.fileno(),os.readlink('/proc/self/fd/'+str(sock.fileno())))
def cpu(pid):
    p=Path('/proc')/str(pid)
    return '/dev/nvidia' not in (p/'maps').read_text() and not any(
        os.readlink(a).startswith('/dev/nvidia') for a in (p/'fd').iterdir())
def ticket(seed,identity):
    return h(wire([RUN,GRANT,seed,identity['pid'],identity['birth'],'GPU0']))
class Task:
    released=False
    checked=False
    reaped=False
    def __init__(self,site,seed,pid,ctl,peer,roster):
        self.site,self.pid,self.seed,self.ctl,self.peer,self.rows=site,pid,seed,ctl,peer,roster
        self.ref=site.current_identity(self)
    def preflight_result(self):
        need(not self.checked and not self.released)
        b=exact(self.ctl,32*(4817+1))
        need(b[:32]==h(wire([RUN,GRANT,self.seed,self.pid,self.rows,vars(pin(self.seed))])))
        self.checked=True
        return SimpleNamespace(seed=self.seed,ordered_keys=self.rows,pins=pin(self.seed),
            h_trajectory_digests=[b[i:i+32].hex() for i in range(32,len(b),32)])
    def authorize_device_once(self):
        s=self.site
        need(not self.released and s.ready and len(s.completed)==SEEDS.index(self.seed))
        need(s.current_identity(self)==self.ref and cpu(self.pid) and s.device_clear())
        self.released=True
        hp07_fd.release(self,ticket(self.seed,self.ref))
        self.ctl.shutdown(1)
    def reconcile_terminal(self,digest,expected_exit):
        b=exact(self.ctl,128)
        need(self.released and b[:32].hex()==digest and self.ctl.recv(1)==b'')
        self.ctl.close()
        pid,status=self.site.wait_record(self.seed,self.pid,"terminal")
        self.reaped=True
        need(pid==self.pid and os.WIFEXITED(status) and os.WEXITSTATUS(status)==expected_exit==0)
        self.site.completed[self.seed]=dict(process=self.ref,exit=0,raw_wait=status,
            stream=digest,summary=b[32:64].hex(),weight=b[64:96].hex(),environment=b[96:].hex())
        return True
class Workers:
    # A full seed has no intermediate trajectory frames. Use EOF, child exit or operator stop.
    approved_timeout=None
    def register_pair(self,seed,parent,remote):
        need(seed==SEEDS[len(self.tasks)])
        self.sockets[seed]=(link(parent),link(remote))
    def start_projected_cpu(self,child,seed,remote,pack):
        need(len(os.listdir('/proc/self/task'))==1 and 'torch.cuda' not in sys.modules)
        a,b=socket.socketpair()
        peer=(link(remote),link(b))
        roster=list(pack.authorised_roster)
        pid=os.fork()
        if pid==0:
            try:
                a.close()
                # Close other control/data channels, including the parent socket of this pair.
                for t in self.tasks.values():t.ctl.close()
                for parent,_ in self.sockets.values():os.close(parent[0])
                os.close(self.counter.fd)
                self.tasks.clear()
                self.seed,self.sock,self.ctl,self.pack=seed,remote,b,pack
                self.active=False
                self.child_pid=os.getpid()
                self.born=int(Path('/proc/self/stat').read_text().rsplit(')',1)[-1].split()[19])
                child(self,seed,remote)
                b.close();remote.close()
            except BaseException as exc:
                try:self.fault_location(exc,seed)
                finally:os._exit(81)
            os._exit(0)
        b.close()
        try:
            proc=Task(self,seed,pid,a,peer,roster)
            self.tasks[seed]=proc
            return proc
        except BaseException as exc:
            self.fault_location(exc)
            try:os.kill(pid,signal.SIGKILL)
            except ProcessLookupError:pass
            self.wait_record(seed,pid,"setup-cleanup");raise
    def stop(self):
        for t in self.tasks.values():
            if not t.reaped:
                try:os.kill(t.pid,signal.SIGKILL)
                except ProcessLookupError:pass
                self.wait_record(t.seed,t.pid,"stop-cleanup");t.reaped=True
    def current_identity(self,t):
        return snap(t.pid,t.seed,*t.peer,self.fd,self.tree,self.domain)
    def initial_identity(self,s,g):
        need(g==GRANT);return self.tasks[s].ref
    def approved(self,r):
        return r==self.tasks[r['seed']].ref and r['host']==self.record['host'] and r['uid']==self.record['uid']
    def channel_matches(self,ch,t,r):
        return link(ch)==self.sockets[t.seed][0] and r['channel'][0]==self.sockets[t.seed][1]
    def cpu_only_since_start(self,r):return not self.tasks[r['seed']].released and cpu(r['pid'])
    def checked_once(self,s):return self.tasks[s].checked
    def historical_receipts_same_grant(self,seeds):
        return tuple(self.tasks)==tuple(seeds)==SEEDS and all(t.checked and t.ref['grant']==GRANT for t in self.tasks.values())
    def confirm_isolated_cpu_child(self,r,s,sock):
        return r==RUN and s==self.seed and sock is self.sock and os.getppid()==self.parent_pid and not self.active
    @contextmanager
    def take_isolated_projection(self,r,s):
        need(r==RUN and self.seed==s and self.pack is not None)
        pack,self.pack=self.pack,None
        yield pack
    def verify_private_projection(self,s,p):
        return p.pin==pin(s) and self.seed==s and self.child_pid==os.getpid() and not self.active
    def report_cpu_match_and_block(self,s,rows,historical):
        need(len(rows)==len(historical)==4817 and s==self.seed and not self.active)
        self.ctl.sendall(h(wire([RUN,GRANT,s,os.getpid(),rows,vars(pin(s))]))+bytes.fromhex(''.join(historical)))
        self.lease_token=ticket(s,dict(pid=os.getpid(),birth=self.born))
        self.device_link=hp07_fd.accept(self.ctl,self.lease_token)
        self.active=True
        self.counter=Counter(self.fd,s)
    def require_active_gpu0_lease(self,r,g,s):
        return r==RUN and self.verify_barrier_and_device_lease(s,g)
    def verify_barrier_and_device_lease(self,s,g):
        return self.active and g==GRANT and s==self.seed and os.getpid()==self.child_pid and os.getppid()==self.parent_pid
    def exclusive_index_directory(self,s):
        need(self.verify_barrier_and_device_lease(s,GRANT));return self.fd
    def seal_child_summary(self,s,terminal,expected,private_reducer):
        need(self.verify_barrier_and_device_lease(s,GRANT) and private_reducer.dest.done)
        need(self.pid_checks==2 and self.device_link.fileno()==-1)
        self.ctl.sendall(bytes.fromhex(terminal+private_reducer.dest.receipt+self.counter.close()+self.envdigest))
        self.ctl.shutdown(1)


    def wait_record(self,seed,pid,phase):
        # Original wait exactly once. Cleanup may observe natural exit or signal.
        child,status=os.waitpid(pid,0)
        at=time.monotonic_ns()
        try:
            slot=SEEDS.index(seed)+1
            put(self.fd,'child%d.wait'%slot,wire([phase,child,status,at]))
        except BaseException:
            if phase=='terminal':
                self.tasks[seed].reaped=True
                raise
        return child,status

    def fault_location(self,exc,seed=None):
        # First observation per process. Compare monotonic timestamps within this boot.
        try:
            at=time.monotonic_ns()
            if getattr(self,'_failure_seen',False):return
            self._failure_seen=True
            role='parent' if seed is None else 'child%d'%(SEEDS.index(seed)+1)
            category=next((k.__name__ for k in (MemoryError,TimeoutError,PermissionError,
                FileNotFoundError,ConnectionError,OSError,AssertionError,AttributeError,
                ImportError,KeyError,IndexError,TypeError,ValueError,RuntimeError,
                OverflowError,ArithmeticError) if isinstance(exc,k)),'other')
            stage='dispatch' if seed is None else 'worker'
            code='unknown'
            line=0
            units={str(self.base/k):k for k in self.files if k.endswith('.py')}
            tb=exc.__traceback__
            while tb is not None:
                c=tb.tb_frame.f_code
                if c.co_filename in units and c.co_name not in ('need','require','check'):
                    code=units[c.co_filename]
                    line=tb.tb_lineno
                    stage={'project_seed':'projection','take':'combo','start_projected_cpu':'fork',
                           'preflight_result':'cpu-receive','take_one_projection':'cpu-projection',
                           'preflight':'cpu-check','report_cpu_match_and_block':'cpu-reply',
                           'barrier':'barrier','confirm_all_three_historical_checks':'cpu-close',
                           'authorize_device_once':'device','checked_model':'model',
                           'commit_restricted_summary_only':'close'}.get(c.co_name,stage)
                tb=tb.tb_next
            put(self.fd,role+'.fault',wire([at,stage,code,line,category]))
        except BaseException:
            pass

    def private_first(self,flags):
        # Only split29's fixed Boolean tree. First failure in this child, private root only.
        def boolean(x):
            if type(x) is dict:return all(boolean(v) for v in x.values())
            if type(x) is tuple:return all(boolean(v) for v in x)
            return type(x) is bool
        need(os.getpid()==self.child_pid and os.getppid()==self.parent_pid and not self.active)
        need(boolean(flags))
        put(self.fd,'child%d.split'%(SEEDS.index(self.seed)+1),wire(flags))
