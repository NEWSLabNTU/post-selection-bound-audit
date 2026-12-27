"""Offline transformations for original operator. Not an issuer. Apply before sealing the successor."""
from pathlib import Path
import hashlib, io, zipfile, difflib
D=Path(__file__).resolve().parent
V=D/'vault.py'
P='cl1307_hp_heldout/parent_r2.py'
S='cl1307_keyan10/hp/controller.py'
O='cl1312_hp_origin/origin_outer.py'
def repl(s,a,b):
    if s.count(a)!=1:raise ValueError('unreviewed input')
    return s.replace(a,b)
def adapt(src):
    d=dict(src)
    if 'projection_vault.py' in src:raise ValueError()
    d['projection_vault.py']=V.read_text(encoding='utf8')
    # Cache lives only in private tmpfs in this bwrap namespace.
    t=repl(d[O],"'TMPDIR':'/tmp',","'TMPDIR':'/tmp','TORCHINDUCTOR_CACHE_DIR':'/tmp/torchinductor',")
    t=repl(t,'disk.f_bavail*disk.f_frsize>=2**31','disk.f_bavail*disk.f_frsize>=100*2**30')
    # The host independently binds the seal before acknowledging the first lease.
    t=repl(t,'    def event(name,fields):\n',"""    def event(name,fields):
        if name=='lease20261006':
            def take(path,limit):
                with os.fdopen(os.open(path,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
                    st=os.fstat(f.fileno())
                    need(st.st_uid==os.geteuid() and st.st_nlink==1 and stat.S_ISREG(st.st_mode))
                    need(path.resolve(strict=True)==path and 0<st.st_size<=limit)
                    v=f.read(st.st_size+1)
                    need(len(v)==st.st_size and os.path.samestat(st,path.lstat()) and os.fstat(f.fileno()).st_ctime_ns==st.st_ctime_ns)
                    return v
            domain=BASE/RUN
            private(domain);private(domain/'projection')
            manifest=take(domain/'projection'/'committed',32<<20)
            ver,identity,history,closed,index=decode(manifest)
            need(ver=='HP07-projection-v1' and identity==sha(raw))
            need(set(index)=={'shared','20261006','20261007','20261008'})
            cpu=take(domain/'cpu.closed',8192)
            need(closed==sha(cpu) and history==fields[3]==decode(cpu)[0])
            put(BASE/(RUN+'.projection'),wire([RUN,identity,history,closed,sha(manifest)]))
""")
    d[O]=t
    d[P]=repl(repl(d[P],'        self.ws,self.triple = sources.shared(self.m,self.io1)',
        """        self.ws,self.triple = sources.shared(self.m,self.io1)
        site.staging.shared(self.triple,self.ws)"""),
        '        self.checks[seed] = checks',
        """        self.site.staging.seed(seed,pack,checks)
        self.checks[seed] = checks""")
    t=repl(d[S],'statv.f_bavail*statv.f_frsize>=2**31','statv.f_bavail*statv.f_frsize>=100*2**30')
    t=repl(t,'            self.counter=Counter(self.fd)',"""            from projection_vault import Stage,Codec
            from cl1306_keyan10.auto.core.identity import DigestList
            os.mkdir('projection',0o700,dir_fd=self.fd)
            os.fsync(self.fd)
            vfd=os.open('projection',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=self.fd)
            # Python child closes this extra directory descriptor; no archive file crosses fork.
            self._projection_fd=vfd
            self.staging=Stage(vfd,Codec(DigestList),sys.argv[2])
            self.counter=Counter(self.fd)""")
    t=repl(t,"        put(self.fd,'cpu.closed',wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()]))",
       """        cpu=wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()])
        self.snapshot=self.staging.confirm(self.history,sha(cpu))
        os.close(self._projection_fd)
        self._projection_fd=None
        put(self.fd,'cpu.closed',cpu)""")
    t=repl(t,"        finally:os.close(self.fd)","""        finally:
            if getattr(self,'_projection_fd',None) is not None:os.close(self._projection_fd)
            os.close(self.fd)""")
    d[S]=t
    k='cl1307_keyan10/hp/workers.py'
    d[k]=repl(d[k],"                os.close(self.counter.fd)","                os.close(self.counter.fd)\n                os.close(self._projection_fd)")
    for n,v in d.items():compile(v,n,'exec')
    return d
if __name__=='__main__':
    data=(D.parent/'a04'/'hp29'/'bound24_r2.zip').read_bytes()
    assert hashlib.sha256(data).hexdigest()=='0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
    outer=zipfile.ZipFile(io.BytesIO(data))
    inner=zipfile.ZipFile(io.BytesIO(outer.read('cl1312_hp_origin/code_only.zip')))
    before={n:inner.read(n).decode() for n in (P,S,'cl1307_keyan10/hp/workers.py')}
    before[O]=outer.read(O).decode()
    after=adapt(before)
    with (D/'delta.diff').open('x',newline='\n',encoding='utf8') as f:
        for name in after:
            print(name,hashlib.sha256(after[name].encode()).hexdigest())
            f.writelines(difflib.unified_diff(before.get(name,'').splitlines(True),after[name].splitlines(True),fromfile='before/'+name,tofile='after/'+name))
