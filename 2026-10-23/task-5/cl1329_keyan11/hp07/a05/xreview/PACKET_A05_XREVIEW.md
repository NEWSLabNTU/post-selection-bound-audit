# HP07-a05 change set: packet for an independent cross-family code review

## 0. What this is

A research pipeline runs once per approved "number" (a01 ... a05) on one Linux host. One run:

1. An acceptance parent process (`parent29.py`, in tmux) checks the live state and the state left by earlier numbers, then registers an order.
2. The host side (`origin_outer.py`) stages a code tree, starts a guest inside `unshare` + `bwrap` (`--clearenv`, only the variables in `ENV`), and supervises it over one socket (`hp07_fd.supervise`), writing one small event file per handshake step.
3. The guest (`entry.py` -> `controller.execute` -> `parent_r2`): the guest parent reads about 24,000 restricted input members ONCE (each read is counted in a ledger; the owner allows at most four reads per member over all numbers, and a05 is the fourth), builds one in-memory "projection" per seed (three seeds, roughly 23 GB each plus about 4 GB shared), forks one child per seed for a CPU check, and only when all three CPU checks pass together writes `cpu.closed`, takes a GPU lease per seed, and the children load weights and run GPU inference.
4. Any exception locks the number. There is no retry inside a number.

History: a02 and a03 failed in the CPU checks. a04 passed all three CPU checks and wrote `cpu.closed`, then child 1 died in `weights.py` line 31 (`torch.use_deterministic_algorithms(True)`) with `KeyError`: torch 2.11 imports `torch._inductor.config`, which calls `getpass.getuser()` to name a default cache folder, and the sandbox has no passwd entry for the uid. Reproduced on synthetic data in the real sandbox; with `TORCHINDUCTOR_CACHE_DIR` set the lookup is not made.

a05 = a04 plus exactly these changes:

- A. `origin_outer.py` `ENV`: one added variable `TORCHINDUCTOR_CACHE_DIR=/tmp/torchinductor` (the sandbox /tmp is a private tmpfs).
- B. "Projection save" asked for by the owner, so that a later failure after the CPU checks need not read the restricted inputs again: new guest file `projection_vault.py` (classes `Codec`, `Stage`, `Restore` are an earlier author's draft, unchanged; class `Quiet` is new and is meant to absorb every failure of the save), two save calls in `parent_r2.py`, the seal inside `controller.confirm_all_three_historical_checks`, a release call in the forked child (`workers.py`) and in the controller's `finally`, and a host routine `bind_projection` in `origin_outer.py` called after the first lease event. Requirement: **a failed or slow save must never stop, change or hang the run** (fail-open). No restore path is used in a05.
- C. Renames a04 -> a05 and digest updates (mechanical; done by `make05.py`, shown below).

The same person built, tested and will launch this. That is why an outside review is asked for. If a05 fails after the input read, no further read is allowed without a new owner decision, so a defect that stops the run after the read is the most expensive kind.

## 1. The substantive diff (a04 -> a05), four files; rename-only and digest-only lines are included as they appear

```diff
--- a/guest/cl1307_hp_heldout/parent_r2.py
+++ b/guest/cl1307_hp_heldout/parent_r2.py
@@ -1,4 +1,4 @@
-"""HP07-a04 in-domain parent adapter. No standalone entry, grant creation or test mode.
+"""HP07-a05 in-domain parent adapter. No standalone entry, grant creation or test mode.
 The site controller must attest the entire import tree before importing this module.
 """
 from contextlib import contextmanager
@@ -15,8 +15,8 @@
 from .sources import RUN, SCOPE, COUNT, digest
 from .pins import CORE, DEPS, PINS
 
-COMBO = frozen({'combo.py':'27ef0fa7bd8b81401540cd4b0f1a856ad97cca31e04f50c5b7e5ca315f30dd14',
-                'origin_r5.py':'ef2f8bb47f1b385b79ac709f6baf4e1909280341c2f39515038c4455b69b990c'})
+COMBO = frozen({'combo.py':'fc9ca1969f5bdb526743ee214a4d7d7dd6d74f068b148b99b7137f2e2eaca58d',
+                'origin_r5.py':'2e083f3726713985d322e5d6f7f0d0b29d6871dac17af1d60e995a64cc95c6fc'})
 
 
 def modules(site):
@@ -144,6 +144,7 @@
         self.pins = {s:pin_scope(site,s) for s in SEEDS}
         self.io1 = sources.Once(site,self.m.COM,'H')
         self.ws,self.triple = sources.shared(self.m,self.io1)
+        if site.staging is not None:site.staging.shared(self.triple,self.ws)
         self.checks = {}
         self.source = None
 
@@ -174,6 +175,7 @@
         if self.source is None:
             self.source = Origin(self.site,self.m.COM,self.grant,self.primary_roster(),self.pins)
         pack,checks = project_seed(self.source,self.m,self.io1,seed,self.ws)
+        if self.site.staging is not None:self.site.staging.seed(seed,pack,checks)
         self.checks[seed] = checks
         return self.site.start_projected_cpu(isolated_child,seed,remote,pack)
 
--- a/guest/cl1307_keyan10/hp/controller.py
+++ b/guest/cl1307_keyan10/hp/controller.py
@@ -1,4 +1,4 @@
-"""HP07-a04. In-domain implementation. The operator binds the exact deployed manifest
+"""HP07-a05. In-domain implementation. The operator binds the exact deployed manifest
 and PC prelog through the original authenticated launcher, outside this import tree."""
 import sys,os,stat,hashlib,importlib,socket,subprocess,resource,time
 from contextlib import contextmanager
@@ -11,7 +11,7 @@
 from .ledger import GRANT,Counter,pin,plan
 from .dispatch import dispatch
 GPU='GPU-ID-X'
-BASE=Path('/home/USERX/cl131/cl1005_multiobj/heldout/pair1303_a04')
+BASE=Path('/home/USERX/cl131/cl1005_multiobj/heldout/pair1303_a05')
 def sha(b):return hashlib.sha256(b).hexdigest()
 def size():
     return int(next(s.split()[1] for s in Path('/proc/meminfo').read_text().splitlines() if s.startswith('MemAvailable:')))*1024
@@ -31,6 +31,7 @@
     return names
 class Site(Workers):
     grant=GRANT;scope=SCOPE;run_id=RUN
+    staging=None
     def __init__(self,record,base,files):
         self.record=record;self.base=base;self.files=files;self.tree=sha(wire(sorted(files.items())))
         self.domain=str(BASE/RUN)
@@ -100,7 +101,9 @@
     def confirm_all_three_historical_checks(self):
         need(self.historical_receipts_same_grant(SEEDS))
         self.history=self.counter.close()
-        put(self.fd,'cpu.closed',wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()]))
+        cpu=wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()])
+        if self.staging is not None:self.staging.confirm(self.history,sha(cpu))
+        put(self.fd,'cpu.closed',cpu)
         return True
     def confirm_mtr06_released_and_lease_241_gpu0(self):
         need(self.history and self.require_ref('mtr_accept_release') and self.device_clear())
@@ -162,12 +165,20 @@
         try:
             need(self.quarantine_ready())
             put(self.fd,'intent',wire([self.parent_pid,self.record,time.time_ns()]))
+            try:
+                # HP07-a05: optional projection save. Any failure here leaves the run as it was.
+                if statv.f_bavail*statv.f_frsize>=100*2**30:
+                    from projection_vault import Quiet
+                    self.staging=Quiet(self.fd,sys.argv[2])
+            except Exception:self.staging=None
             self.counter=Counter(self.fd)
             yield self
         except BaseException as exc:
             self.fault_location(exc)
             self.stop();put(self.fd,'stop',wire([RUN,GRANT,'LOCK',time.time_ns()]));raise
-        finally:os.close(self.fd)
+        finally:
+            if self.staging is not None:self.staging.drop()
+            os.close(self.fd)
 def execute(admission,base,files):
     # Admission is already authenticated out of band. No token, default, or local CLI path.
     site=Site(admission,base,files)
--- a/guest/cl1307_keyan10/hp/workers.py
+++ b/guest/cl1307_keyan10/hp/workers.py
@@ -74,6 +74,7 @@
                 for t in self.tasks.values():t.ctl.close()
                 for parent,_ in self.sockets.values():os.close(parent[0])
                 os.close(self.counter.fd)
+                if self.staging is not None:self.staging.leave()
                 self.tasks.clear()
                 self.seed,self.sock,self.ctl,self.pack=seed,remote,b,pack
                 self.active=False
--- a/outer/cl1312_hp_origin/origin_outer.py
+++ b/outer/cl1312_hp_origin/origin_outer.py
@@ -16,16 +16,16 @@
 import time
 import zipfile
 
-RUN='HP07-a04'
+RUN='HP07-a05'
 HOME=Path('/home/USERX/cl131/cl1005_multiobj/heldout')
-CODE=HOME/'HP07-a04.code'
-BASE=HOME/'pair1303_a04'
+CODE=HOME/'HP07-a05.code'
+BASE=HOME/'pair1303_a05'
 PY='/mnt/evo/USERX/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
-MANIFEST='448e30a1b78857dbdeba5d935ee2d53c710c8b35967136b9925e0a0070031b5a'
-TREE='a763acddf3fadd11ea9120e5a298e498f7d8946cadac2bb4e9ae9f6d0ec60f38'
+MANIFEST='4205355ff4238896948fec31ebf2f8f161ad9190fbdb592888e508239cda7f9d'
+TREE='a224975dff9ebe7c4e5ef3f89b4a14e1936a1cf6a9c2be748bb0d797e679369e'
 OBJECTS='972992bd15dfe7d9ddc016853db5f8ec2da56fe6fcb0204076ff1c01e36642ef'
-BUNDLE='527e1b4519c152baeb1a7bb30aa3e9b8596ed3aaf49c2c7cfd5d7d224368cf97'
-LINK='cb6607623486439e304febe6cfbf3f844f8d3b2eaf80b6e80d79b2f35f773f66'
+BUNDLE='c62f1cab7be1ff4dd572e7f9367518ed642be9865cae4216da529b1bb0b78762'
+LINK='6e559df885ca4995891ffb78ff1fe8f92cba0276fef58719eefb41b5b5783af3'
 GRANT='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
 REQUEST='12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672'
 REVIEWS=['e32966df65da021864d2828f156dfeb4e8f59b435861e186f20fb56cf2c62485',
@@ -38,7 +38,7 @@
 BUDGET={'planned':PLANNED, 'cpu_h':{'6','7','8'},'process_allowance':{'6','7','8'},
         'gpu':{'model','contexts','workspace','inputs_outputs','reserve'}}
 ENV={'PATH':str(Path(PY).parent)+':/usr/bin:/bin','LANG':'C.UTF-8','HOME':'/tmp',
-     'TMPDIR':'/tmp','XDG_CACHE_HOME':'/tmp/xdg','TORCH_HOME':'/tmp/torch','MPLCONFIGDIR':'/tmp/mpl',
+     'TMPDIR':'/tmp','TORCHINDUCTOR_CACHE_DIR':'/tmp/torchinductor','XDG_CACHE_HOME':'/tmp/xdg','TORCH_HOME':'/tmp/torch','MPLCONFIGDIR':'/tmp/mpl',
      'OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1',
      'CUDA_VISIBLE_DEVICES':'0','CUDA_DEVICE_ORDER':'PCI_BUS_ID','CUBLAS_WORKSPACE_CONFIG':':4096:8'}
 def need(x):
@@ -136,8 +136,8 @@
         m=z.read('files.json')
         need(sha(m)==MANIFEST)
         files=decode(m)
-        need(len(files)==53 and sha(wire(sorted(files.items())))==TREE)
-        need(len(z.namelist())==54 and set(z.namelist())==set(files)|{'files.json'})
+        need(len(files)==54 and sha(wire(sorted(files.items())))==TREE)
+        need(len(z.namelist())==55 and set(z.namelist())==set(files)|{'files.json'})
         payload={'files.json':m}
         for name,h in files.items():
             need(re.fullmatch(r'[a-zA-Z0-9_./]+',name) and not name.startswith('/'))
@@ -197,6 +197,31 @@
     need(avail>minimum and disk.f_bavail*disk.f_frsize>=2**31)
     current(site)
 
+def bind_projection(raw,fields):
+    """HP07-a05. After the first lease record: if the guest committed a projection, bind it to
+    cpu.closed in one host record. Never raises; an absent projection leaves no record."""
+    try:
+        def take(path,limit):
+            with os.fdopen(os.open(path,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
+                st=os.fstat(f.fileno())
+                need(st.st_uid==os.geteuid() and st.st_nlink==1 and stat.S_ISREG(st.st_mode))
+                need(path.resolve(strict=True)==path and 0<st.st_size<=limit)
+                v=f.read(st.st_size+1)
+                need(len(v)==st.st_size and os.path.samestat(st,path.lstat()) and os.fstat(f.fileno()).st_ctime_ns==st.st_ctime_ns)
+                return v
+        domain=BASE/RUN
+        private(domain);private(domain/'projection')
+        manifest=take(domain/'projection'/'committed',32<<20)
+        ver,identity,history,closed,index=decode(manifest)
+        need(ver=='HP07-projection-v1' and identity==sha(raw))
+        need(set(index)=={'shared','20261006','20261007','20261008'})
+        cpu=take(domain/'cpu.closed',8192)
+        need(closed==sha(cpu) and history==fields[3]==decode(cpu)[0])
+        put(BASE/(RUN+'.projection'),wire([RUN,identity,history,closed,sha(manifest)]))
+        return True
+    except Exception:
+        return False
+
 def invoke(raw,site):
     """Original operator, outside the guest. All exceptions lock this number."""
     import resource,types,socket
@@ -215,6 +240,7 @@
     args=private_prefix()+bridge.sandbox(record,ENV,argv)
     def event(name,fields):
         put(BASE/(RUN+'.'+name),wire([RUN,sha(raw),time.time_ns(),fields]))
+        if name=='lease20261006':bind_projection(raw,fields)
     host,peer=bridge.channel()
     current(site)
     with host,peer,subprocess.Popen(args,stdin=peer,stdout=subprocess.PIPE,
@@ -242,7 +268,7 @@
             if len(buf)+len(part)>128:overflow=True
             elif not overflow:buf.extend(part)
         rc=proc.wait()
-        match=re.fullmatch(rb'HP07-a04 PENDING_PC ([0-9a-f]{64})\n',bytes(buf))
+        match=re.fullmatch(rb'HP07-a05 PENDING_PC ([0-9a-f]{64})\n',bytes(buf))
         proof=match[1].decode('ascii') if parent is not None and rc==0 and match and not overflow else None
         put(BASE/(RUN+'.exit'),wire([RUN,parent,proc.pid,rc,proof,time.time_ns()]))
         if parent is None and rc==80:
```

## 2. Full a05 text of the files involved (line numbers added)

### guest: projection_vault.py

```python
   1| """In-domain CPU projections only. No site access, launcher, grant issuer or executable deserialization.
   2| fd is an already verified new private directory. Preserve incomplete files but never restore them.
   3| The trusted parent supplies the receipt SHA separately from the archive and owns one-use authorization.
   4| """
   5| import hashlib, json, math, os, stat, struct
   6| from types import MappingProxyType as Frozen, SimpleNamespace as NS
   7| import numpy as np
   8| 
   9| SEEDS=(20261006,20261007,20261008)
  10| VERSION='HP07-projection-v1'
  11| CAP=96<<30
  12| BLOCK=1<<30
  13| META=32<<20
  14| COMMON='key rec day L cache_hash cache meta ctx18 speed'.split()
  15| LOCAL='side single hist'.split()
  16| EXTRA='coefficients f0_columns bound_f0_columns header companions'.split()
  17| def require(ok):
  18|     if not ok: raise ValueError('HP projection held')
  19| def sha(b):return hashlib.sha256(b).hexdigest()
  20| def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
  21| def unjson(b):
  22|     x=json.loads(b)
  23|     require(wire(x)==b)
  24|     return x
  25| def pin(x):
  26|     return isinstance(x,str) and len(x)==64 and all(c in '0123456789abcdef' for c in x)
  27| def root(fd):
  28|     s=os.fstat(fd)
  29|     require(stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==os.geteuid())
  30| def inspect(fd,name,f):
  31|     s=os.fstat(f)
  32|     require(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o400 and s.st_uid==os.geteuid() and s.st_nlink==1)
  33|     require(os.path.samestat(s,os.stat(name,dir_fd=fd,follow_symlinks=False)))
  34|     return s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns
  35| def fresh(fd,name):
  36|     f=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o400,dir_fd=fd)
  37|     return os.fdopen(f,'wb')
  38| def opened(fd,name):
  39|     f=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,dir_fd=fd)
  40|     return os.fdopen(f,'rb')
  41| def persist(fd,name,b):
  42|     with fresh(fd,name) as f:
  43|         require(f.write(b)==len(b))
  44|         f.flush();os.fsync(f.fileno())
  45|     os.fsync(fd)
  46|     require(read(fd,name,sha(b))==b)
  47|     return sha(b)
  48| def read(fd,name,want):
  49|     with opened(fd,name) as f:
  50|         st=inspect(fd,name,f.fileno())
  51|         require(0<st[2]<=META)
  52|         b=f.read(st[2]+1)
  53|         require(len(b)==st[2] and sha(b)==want and inspect(fd,name,f.fileno())==st)
  54|         return b
  55| 
  56| class Codec:
  57|     """No pickle. Binary ndarray records preserve exact float bits, including NaNs."""
  58|     def __init__(self,DigestList):
  59|         self.DigestList=DigestList
  60|     def encode(self,x):
  61|         chunks=[]
  62|         def blob(b):
  63|             chunks.append(b)
  64|             return len(b)
  65|         def save(v):
  66|             t=type(v)
  67|             if v is None or t in (str,int,bool):return v
  68|             if t is float:return ['f',struct.pack('>d',v).hex()]
  69|             if t is bytes:return ['b',blob(v)]
  70|             if t is self.DigestList:return ['g',blob(v.raw)]
  71|             if t in (tuple,list):return ['t' if t is tuple else 'l',[save(z) for z in v]]
  72|             if t in (dict,Frozen):return ['m' if t is Frozen else 'd',[[save(k),save(z)] for k,z in v.items()]]
  73|             require(t is np.ndarray or isinstance(v,np.generic))
  74|             a=np.asarray(v)
  75|             require(a.dtype.kind in 'buif' and not a.dtype.hasobject and a.flags.c_contiguous)
  76|             return ['a' if t is np.ndarray else 's',a.dtype.str,list(a.shape),blob(a.tobytes('C'))]
  77|         m=wire(save(x))
  78|         require(len(m)<=META and 8+len(m)+sum(map(len,chunks))<=BLOCK)
  79|         return b''.join([struct.pack('>Q',len(m)),m,*chunks])
  80|     def decode(self,b):
  81|         require(type(b) is bytes and 8<=len(b)<=BLOCK)
  82|         pos=8+struct.unpack('>Q',b[:8])[0]
  83|         require(8<pos<=min(len(b),META+8))
  84|         def blob(n):
  85|             nonlocal pos
  86|             require(type(n) is int and 0<=n<=len(b)-pos)
  87|             pos+=n
  88|             return memoryview(b)[pos-n:pos]
  89|         def restore(v):
  90|             if v is None or type(v) in (str,int,bool):return v
  91|             require(type(v) is list and len(v) in (2,4))
  92|             t=v[0]
  93|             if t=='f':return struct.unpack('>d',bytes.fromhex(v[1]))[0]
  94|             if t=='b':return bytes(blob(v[1]))
  95|             if t=='g':
  96|                 x=blob(v[1]);require(len(x)%32==0)
  97|                 return self.DigestList([x[i:i+32].hex() for i in range(0,len(x),32)],len(x)//32)
  98|             if t in ('t','l'):return (tuple if t=='t' else list)(restore(k) for k in v[1])
  99|             if t in ('m','d'):
 100|                 d={}
 101|                 for k,z in v[1]:
 102|                     k=restore(k);require(k not in d);d[k]=restore(z)
 103|                 return Frozen(d) if t=='m' else d
 104|             require(t in ('a','s') and len(v)==4)
 105|             dt=np.dtype(v[1]);shape=tuple(v[2])
 106|             require(dt.str==v[1] and dt.kind in 'buif' and not dt.hasobject and len(shape)<=12)
 107|             require(all(type(i) is int and 0<=i<=BLOCK for i in shape) and dt.itemsize*math.prod(shape)==v[3])
 108|             a=np.frombuffer(blob(v[3]),dtype=dt).reshape(shape)
 109|             require(not a.flags.writeable and (t=='a' or not shape))
 110|             return a if t=='a' else a[()]
 111|         out=restore(unjson(b[8:pos]))
 112|         require(pos==len(b))
 113|         return out
 114| 
 115| class Stage:
 116|     """Parent writes only the whitelisted CPU pack before fork. No receipt until CPU barrier."""
 117|     def __init__(self,fd,codec,identity,cap=CAP):
 118|         root(fd)
 119|         require(not os.listdir(fd) and pin(identity) and 0<cap<=CAP)
 120|         self.fd=fd;self.codec=codec;self.identity=identity;self.left=cap
 121|         self.index={};self.sealed=False
 122|     def write(self,name,items):
 123|         require(not self.sealed and name not in self.index)
 124|         records=[]
 125|         with fresh(self.fd,name) as f:
 126|             for item in items:
 127|                 b=self.codec.encode(item)
 128|                 self.left-=len(b)
 129|                 require(self.left>=0 and f.write(b)==len(b))
 130|                 records.append([len(b),sha(b)])
 131|                 del b
 132|             f.flush();os.fsync(f.fileno())
 133|         os.fsync(self.fd)
 134|         # Verify each frame from the actual destination before permitting the next step.
 135|         with opened(self.fd,name) as f:
 136|             st=inspect(self.fd,name,f.fileno())
 137|             for size,digest in records:require(sha(f.read(size))==digest)
 138|             require(f.read(1)==b'' and inspect(self.fd,name,f.fileno())==st)
 139|         self.index[name]=[list(st),records]
 140|     def shared(self,triple,windows):
 141|         require(not self.index)
 142|         self.rows=tuple((w.key,w.rec,w.day) for w in windows)
 143|         require(self.rows==tuple(triple[1]) and len(self.rows)>0)
 144|         def items():
 145|             yield triple
 146|             for w in windows:yield {k:getattr(w,k) for k in COMMON}
 147|         self.write('shared',items())
 148|     def seed(self,seed,pack,checks):
 149|         require(1<=len(self.index)<=3 and SEEDS[len(self.index)-1]==seed==pack.pin.seed)
 150|         require(pack.grant==pack.pin.grant and tuple(pack.authorised_roster)==self.rows)
 151|         require(tuple((w.key,w.rec,w.day) for w in pack.windows)==self.rows)
 152|         require(tuple(checks)==tuple(r[0] for r in self.rows) and all(pin(d) for d in checks.values()))
 153|         def items():
 154|             yield (seed,vars(pack.pin),{k:getattr(pack,k) for k in EXTRA},checks)
 155|             for w in pack.windows:
 156|                 require(w.system==seed and w.kind is w.single['a_type'])
 157|                 yield {k:getattr(w,k) for k in LOCAL}
 158|         self.write(str(seed),items())
 159|     def confirm(self,history,closed):
 160|         # Called synchronously inside confirm_all_three_historical_checks, before AUTH.
 161|         require(not self.sealed and pin(history) and pin(closed) and len(self.index)==4)
 162|         self.sealed=True
 163|         manifest=wire([VERSION,self.identity,history,closed,self.index])
 164|         require(len(manifest)<=META)
 165|         for name,(st,_) in self.index.items():
 166|             with opened(self.fd,name) as f:require(list(inspect(self.fd,name,f.fileno()))==st)
 167|         return persist(self.fd,'committed',manifest)
 168| 
 169| class Restore:
 170|     """Root mounted read-only; each read requires independent, externally bound receipt and one-use claim."""
 171|     def __init__(self,fd,codec,expected,identity,history,closed,claim):
 172|         root(fd)
 173|         require(all(pin(x) for x in (expected,identity,history,closed)))
 174|         require(claim(expected,identity,history,closed) is True)
 175|         self.fd=fd;self.codec=codec
 176|         version,link,h,c,self.index=unjson(read(fd,'committed',expected))
 177|         require([version,link,h,c]==[VERSION,identity,history,closed])
 178|         require(set(self.index)=={'shared',*map(str,SEEDS)})
 179|         self.pos=0
 180|     def frames(self,name):
 181|         st,items=self.index[name]
 182|         with opened(self.fd,name) as f:
 183|             require(list(inspect(self.fd,name,f.fileno()))==st)
 184|             for size,digest in items:
 185|                 require(type(size) is int and 8<=size<=BLOCK)
 186|                 b=f.read(size)
 187|                 require(len(b)==size and sha(b)==digest)
 188|                 yield self.codec.decode(b)
 189|             require(f.read(1)==b'' and list(inspect(self.fd,name,f.fileno()))==st)
 190|     def shared(self,independent):
 191|         require(self.pos==0);self.pos=-1
 192|         it=self.frames('shared')
 193|         triple=next(it);self.common=tuple(it)
 194|         self.rows=tuple((d['key'],d['rec'],d['day']) for d in self.common)
 195|         require(len(self.rows)>0 and self.rows==tuple(triple[1])==tuple(independent(*triple)))
 196|         self.pos=1
 197|         return triple
 198|     def seed(self,seed,approved_pin,encode_history):
 199|         require(1<=self.pos<=3 and seed==SEEDS[self.pos-1])
 200|         count=self.pos;self.pos=-1
 201|         it=self.frames(str(seed))
 202|         s,fields,extra,checks=next(it)
 203|         require(seed==s==approved_pin.seed and fields==vars(approved_pin) and set(extra)==set(EXTRA))
 204|         windows=[]
 205|         for i,loc in enumerate(it):
 206|             require(i<len(self.rows) and set(loc)==set(LOCAL))
 207|             w=NS(**self.common[i],**loc,system=seed,kind=loc['single']['a_type'])
 208|             require(checks[w.key]==sha(encode_history(w.hist['final'])))
 209|             windows.append(w)
 210|         require(len(windows)==len(self.rows)==len(checks))
 211|         self.pos=count+1
 212|         return NS(**extra,windows=tuple(windows),authorised_roster=list(self.rows),
 213|                   grant=approved_pin.grant,pin=approved_pin,
 214|                   anchor_speed=Frozen({w.key:w.speed for w in windows})),Frozen(checks)
 215| 
 216| class Quiet:
 217|     """HP07-a05 fail-open holder (research 11). The run owns one instance in the parent.
 218|     The first failure of any step ends the save for this run: one small marker is left in
 219|     the run domain (step name and builtin exception class only), nothing is raised, and no
 220|     later step writes. Only Exception is absorbed. A forked child calls leave() at once."""
 221|     def __init__(self,fd,identity):
 222|         self.fd=fd;self.vfd=None;self.stage=None;self.state='open';self.receipt=None
 223|         try:
 224|             from cl1306_keyan10.auto.core.identity import DigestList
 225|             os.mkdir('projection',0o700,dir_fd=fd)
 226|             os.fsync(fd)
 227|             self.vfd=os.open('projection',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=fd)
 228|             self.stage=Stage(self.vfd,Codec(DigestList),identity)
 229|         except Exception as exc:self._held('open',exc)
 230|     def _held(self,step,exc):
 231|         self.state='held';self.stage=None
 232|         try:
 233|             category=type(exc).__name__ if type(exc).__module__=='builtins' else 'other'
 234|             b=wire([VERSION,step,category])
 235|             f=os.open('projection.held',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o400,dir_fd=self.fd)
 236|             try:
 237|                 os.write(f,b);os.fsync(f)
 238|             finally:os.close(f)
 239|         except Exception:pass
 240|         self.drop()
 241|     def drop(self):
 242|         v,self.vfd=self.vfd,None
 243|         if v is not None:
 244|             try:os.close(v)
 245|             except OSError:pass
 246|     def leave(self):
 247|         self.state='left';self.stage=None
 248|         self.drop()
 249|     def shared(self,triple,windows):
 250|         if self.state!='open':return
 251|         try:self.stage.shared(triple,windows)
 252|         except Exception as exc:self._held('shared',exc)
 253|     def seed(self,seed,pack,checks):
 254|         if self.state!='open':return
 255|         try:self.stage.seed(seed,pack,checks)
 256|         except Exception as exc:self._held('seed%d'%(SEEDS.index(seed)+1) if seed in SEEDS else 'seed',exc)
 257|     def confirm(self,history,closed):
 258|         if self.state!='open':return None
 259|         try:
 260|             self.receipt=self.stage.confirm(history,closed)
 261|             self.state='sealed'
 262|         except Exception as exc:self._held('confirm',exc)
 263|         self.drop()
 264|         return self.receipt
```

### guest: cl1307_keyan10/hp/controller.py

```python
   1| """HP07-a05. In-domain implementation. The operator binds the exact deployed manifest
   2| and PC prelog through the original authenticated launcher, outside this import tree."""
   3| import sys,os,stat,hashlib,importlib,socket,subprocess,resource,time
   4| from contextlib import contextmanager
   5| from pathlib import Path
   6| from cl1307_hp_heldout import parent_r2 as parent,weights
   7| from cl1307_hp_heldout.sources import SCOPE
   8| from cl1306_keyan10.auto.core import resident
   9| from .workers import Workers
  10| from .receipt import need,wire,put,combined,RUN,SEEDS
  11| from .ledger import GRANT,Counter,pin,plan
  12| from .dispatch import dispatch
  13| GPU='GPU-ID-X'
  14| BASE=Path('/home/USERX/cl131/cl1005_multiobj/heldout/pair1303_a05')
  15| def sha(b):return hashlib.sha256(b).hexdigest()
  16| def size():
  17|     return int(next(s.split()[1] for s in Path('/proc/meminfo').read_text().splitlines() if s.startswith('MemAvailable:')))*1024
  18| def smi(q):
  19|     return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+q,'--format=csv,noheader,nounits'],
  20|          stderr=subprocess.DEVNULL,timeout=40,stdin=subprocess.DEVNULL).decode('ascii').strip()
  21| def available():
  22|     uid,m=smi('gpu=uuid,memory.free').split(', ')
  23|     need(uid==GPU and smi('compute-apps=pid')=='')
  24|     return int(m)*1048576
  25| def match(p,d):
  26|     need(p.resolve(strict=True)==p and p.is_file() and sha(p.read_bytes())==d)
  27| def libs():
  28|     names=sorted({s.split()[-1] for s in Path('/proc/self/maps').read_text().splitlines()
  29|         if '.so' in s and any(i in s for i in ('libcuda','libtorch','libcublas','libcudnn'))})
  30|     need(any('libcuda' in s for s in names))
  31|     return names
  32| class Site(Workers):
  33|     grant=GRANT;scope=SCOPE;run_id=RUN
  34|     staging=None
  35|     def __init__(self,record,base,files):
  36|         self.record=record;self.base=base;self.files=files;self.tree=sha(wire(sorted(files.items())))
  37|         self.domain=str(BASE/RUN)
  38|         self.parent_pid=os.getpid()
  39|         self.ready=False;self.tasks={};self.sockets={};self.completed={};self.parent_records=self
  40|         self.bound=False;self.fd=None;self.proof=None
  41|     def require_ref(self,k):
  42|         x=self.record['evidence'][k]
  43|         need(len(x)==64 and len(bytes.fromhex(x))==32 and int(x,16)>0)
  44|         return True
  45|     def owner_grant_and_counter_committed(self):
  46|         r=self.record
  47|         need((r['grant'],r['run'],r['scope'],r['authority'],r['tree'])==(GRANT,RUN,SCOPE,
  48|             '12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672',self.tree))
  49|         need(r['objects']==[list(x) for x in plan()] and r['host']==socket.gethostname() and r['uid']==os.geteuid()!=0)
  50|         return all(self.require_ref(k) for k in ('technical_review','pc_prelog','origin_admission','mtr_accept_release'))
  51|     def pair_and_history_admitted(self,r,s):return r==RUN and s==SEEDS and self.record['phases']==['H','pair']
  52|     def verified_bytes_policy_bound(self):
  53|         # Policy before opening. Success for any member requires the existing
  54|         # same-FD reader, verified bytes and closure in the original counter.
  55|         refs=self.record['evidence']
  56|         need(refs['lifetime_decision']=='d5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd')
  57|         need(refs['bytes_decision']=='2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c')
  58|         need(self.record['objects']==[list(x) for x in plan()])
  59|         return self.require_ref('origin_admission') and self.require_ref('original_domain')
  60|     def isolation_and_restricted_exit_proven(self):return self.require_ref('original_domain')
  61|     def evaluate_or_reopen_enabled(self):return self.record['operations']!=['cpu_once','gpu0_once']
  62|     def supervised_parent_tree_pinned(self):
  63|         need(self.base.resolve(strict=True)==self.base and self.tree==self.record['tree'])
  64|         need(sys.flags.isolated and not sys.flags.optimize and sys.dont_write_bytecode)
  65|         need(os.environ.get('CUDA_VISIBLE_DEVICES')=='0' and os.environ.get('CUDA_DEVICE_ORDER')=='PCI_BUS_ID')
  66|         need(os.environ.get('CUBLAS_WORKSPACE_CONFIG')==':4096:8')
  67|         need(os.environ.get('OPENBLAS_NUM_THREADS')==os.environ.get('OMP_NUM_THREADS')=='1')
  68|         need(len(os.listdir('/proc/self/task'))==1)
  69|         need(os.getpid()==self.parent_pid and self.record['python']==sys.executable)
  70|         match(Path(sys.executable).resolve(),self.record['python_sha256'])
  71|         for rel,d in self.files.items():match(self.base/rel,d)
  72|         return True
  73|     def cpu_memory_budget_proven(self):
  74|         if self.bound:return self.budget
  75|         m=self.record['budget'];self.gpu=m['gpu']
  76|         self.budget=resident.reserve(size(),m['planned'],{int(k):v for k,v in m['cpu_h'].items()},
  77|             {int(k):v for k,v in m['process_allowance'].items()},dict(self.gpu,free=available()))
  78|         return self.budget
  79|     def quarantine_ready(self):
  80|         st=os.fstat(self.fd)
  81|         return stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.geteuid()
  82|     def bind_sources_without_reopen(self):
  83|         need(not self.bound);self.bound=True;return True
  84|     def same_bound_sources(self,g):return self.bound and g==GRANT
  85|     def verified_modules(self,core,deps,combo):
  86|         for rel,d in core.items():need(self.files['cl1306_keyan10/auto/'+rel]==d)
  87|         for rel,d in combo.items():need(self.files['cl1307_hp_combo/'+rel]==d)
  88|         loaded={}
  89|         for rel in list(deps)+['ho_common.py','cl1005_core.py','ho_core.py']:
  90|             if rel in deps:need(self.files[rel]==deps[rel])
  91|             name=rel.removesuffix('.py').removesuffix('/__init__').replace('/','.')
  92|             mod=importlib.import_module(name)
  93|             need(Path(mod.__file__).resolve()==self.base/rel)
  94|             loaded[name]=mod
  95|         return loaded
  96|     def approved_input_pins(self,s):return pin(s)
  97|     def member(self,*args):return self.counter.member(*args)
  98|     def device_clear(self):return available()>sum(self.gpu.values())
  99|     def updated_cpu_and_device_capacity(self):
 100|         return size()>sum(self.record['budget']['planned'].values()) and self.device_clear()
 101|     def confirm_all_three_historical_checks(self):
 102|         need(self.historical_receipts_same_grant(SEEDS))
 103|         self.history=self.counter.close()
 104|         cpu=wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()])
 105|         if self.staging is not None:self.staging.confirm(self.history,sha(cpu))
 106|         put(self.fd,'cpu.closed',cpu)
 107|         return True
 108|     def confirm_mtr06_released_and_lease_241_gpu0(self):
 109|         need(self.history and self.require_ref('mtr_accept_release') and self.device_clear())
 110|         self.ready=True;return True
 111|     def model_source_manifest(self):return (self.base/'bound_seed2.json').read_bytes()
 112|     def attest_model_tree(self,tree,d):
 113|         need(tree==weights.TREE)
 114|         for k in ('unitraj/models/autobot/autobot.py','unitraj/models/base_model/base_model.py',
 115|                   'unitraj/datasets/common_utils.py','unitraj/configs/config.yaml','unitraj/configs/method/autobot.yaml'):
 116|             match(Path(tree)/k,d[k])
 117|         return True
 118|     def check_loaded_model_code(self,mod,d):
 119|         return Path(mod.__file__).resolve()==Path(weights.TREE)/'unitraj/models/autobot/autobot.py'
 120|     def accept_actual_runtime(self,s,info,header):
 121|         self.identity=info
 122|         need(s==self.seed and all(info[k]==header[k] for k in ('checkpoint_sha256','config_fingerprint','autobot_sha256',
 123|             'run_id','global_step','epoch_completed','matmul_precision','deterministic')))
 124|         return True
 125|     def attest_runtime(self,s,ad):
 126|         t=ad.torch
 127|         need(self.verify_barrier_and_device_lease(s,GRANT) and ad.identity==self.identity)
 128|         need(ad.model.training is False and t.cuda.device_count()==1 and t.cuda.current_device()==0)
 129|         need(t.get_float32_matmul_precision()=='highest' and t.are_deterministic_algorithms_enabled())
 130|         need(t.backends.cudnn.deterministic and not t.backends.cudnn.benchmark)
 131|         import hp07_fd
 132|         need(smi('gpu=uuid')==GPU==hp07_fd.GPU and hp07_fd.attest(self) is True)
 133|         return True
 134|     def verify_frozen_runtime(self,s,ad):return self.attest_runtime(s,ad)
 135|     def record_model_completion(self,s,identity,calls,items):
 136|         need(identity==self.identity and calls>0 and items>0)
 137|         self.envdigest=put(self.fd,str(s)+'.env',wire([s,os.getpid(),self.born,GPU,identity,libs(),calls,items,
 138|             resource.getrusage(resource.RUSAGE_SELF).ru_maxrss]))
 139|         return True
 140|     def original_exits_and_eof_bound(self,seeds):return tuple(self.completed)==seeds and all(t.reaped for t in self.tasks.values())
 141|     def counters_reconciled(self):return self.counter.fd is None and all(len(c['weight'])==64 for c in self.completed.values())
 142|     def only_approved_restricted_scalars_and_index(self):return self.quarantine_ready() and not self.evaluate_or_reopen_enabled()
 143|     def commit_restricted_summary_only(self,results):
 144|         self.proof=combined(self.fd,GRANT,results,self.completed);return True
 145|     def first_descriptor(self,opened,ticket):
 146|         need(ticket.book is self.counter and self.counter.seq==1 and not hasattr(self,'first_ns'))
 147|         self.first_ns=opened
 148|         put(self.fd,'first.fd',wire([RUN,GRANT,self.parent_pid,opened,self.counter.chain.hex()]))
 149|     def durable_pending_pc(self):
 150|         # Only the administrative projection. The private summary is never reopened.
 151|         children={s:{k:self.completed[s][k] for k in ('process','exit','raw_wait','weight')}
 152|                   for s in SEEDS}
 153|         put(self.fd,'admin.closed',wire([RUN,GRANT,self.first_ns,self.history,self.proof,children]))
 154|         self.pending=put(self.fd,'pending.pc',wire([RUN,GRANT,self.history,self.proof,'PENDING_PC',time.time_ns()]))
 155|         return True
 156|     def close_projection_lifetime(self,r):return r==RUN and bool(self.pending)
 157|     @contextmanager
 158|     def consumed_scope(self,scope):
 159|         need(scope==SCOPE and self.owner_grant_and_counter_committed() and self.supervised_parent_tree_pinned())
 160|         need(self.isolation_and_restricted_exit_proven() and self.verified_bytes_policy_bound())
 161|         need(BASE.resolve(strict=True)==BASE and not self.evaluate_or_reopen_enabled())
 162|         statv=os.statvfs(BASE);need(statv.f_bavail*statv.f_frsize>=2**31)
 163|         os.mkdir(self.domain,0o700)
 164|         self.fd=os.open(self.domain,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
 165|         try:
 166|             need(self.quarantine_ready())
 167|             put(self.fd,'intent',wire([self.parent_pid,self.record,time.time_ns()]))
 168|             try:
 169|                 # HP07-a05: optional projection save. Any failure here leaves the run as it was.
 170|                 if statv.f_bavail*statv.f_frsize>=100*2**30:
 171|                     from projection_vault import Quiet
 172|                     self.staging=Quiet(self.fd,sys.argv[2])
 173|             except Exception:self.staging=None
 174|             self.counter=Counter(self.fd)
 175|             yield self
 176|         except BaseException as exc:
 177|             self.fault_location(exc)
 178|             self.stop();put(self.fd,'stop',wire([RUN,GRANT,'LOCK',time.time_ns()]));raise
 179|         finally:
 180|             if self.staging is not None:self.staging.drop()
 181|             os.close(self.fd)
 182| def execute(admission,base,files):
 183|     # Admission is already authenticated out of band. No token, default, or local CLI path.
 184|     site=Site(admission,base,files)
 185|     dispatch(parent.Authority(site))
 186|     return site.pending
```

### guest: cl1307_keyan10/hp/workers.py

```python
   1| """Linux CPU children; socketpair control frames are fixed length, no object deserialization."""
   2| import hp07_fd
   3| import hashlib,os,sys,signal,socket,stat,time
   4| from pathlib import Path
   5| from contextlib import contextmanager
   6| from types import SimpleNamespace
   7| from cl1306_keyan10.auto.core.transport import exact
   8| from .receipt import RUN,SEEDS,put,wire,need
   9| from .ledger import Counter,pin,GRANT
  10| def h(b):return hashlib.sha256(b).digest()
  11| def snap(pid,seed,data,control,root,tree,domain):
  12|     p=Path('/proc')/str(pid)
  13|     for i,x in (data,control):need(os.readlink(p/'fd'/str(i))==x)
  14|     st=(p/'stat').read_text().rsplit(')',1)[-1].split()
  15|     need(st[0]!='Z' and int(st[1])==os.getpid() and p.stat().st_uid==os.getuid())
  16|     need((p/'exe').resolve()==Path(sys.executable).resolve())
  17|     return dict(host=socket.gethostname(),boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
  18|         birth=int(st[19]),pid=pid,uid=p.stat().st_uid,seed=seed,grant=GRANT,channel=(data,control),
  19|         executable=str((p/'exe').resolve()),runtime=sys.version,loaded_tree=tree,private_domain=domain)
  20| def link(sock):return (sock.fileno(),os.readlink('/proc/self/fd/'+str(sock.fileno())))
  21| def cpu(pid):
  22|     p=Path('/proc')/str(pid)
  23|     return '/dev/nvidia' not in (p/'maps').read_text() and not any(
  24|         os.readlink(a).startswith('/dev/nvidia') for a in (p/'fd').iterdir())
  25| def ticket(seed,identity):
  26|     return h(wire([RUN,GRANT,seed,identity['pid'],identity['birth'],'GPU0']))
  27| class Task:
  28|     released=False
  29|     checked=False
  30|     reaped=False
  31|     def __init__(self,site,seed,pid,ctl,peer,roster):
  32|         self.site,self.pid,self.seed,self.ctl,self.peer,self.rows=site,pid,seed,ctl,peer,roster
  33|         self.ref=site.current_identity(self)
  34|     def preflight_result(self):
  35|         need(not self.checked and not self.released)
  36|         b=exact(self.ctl,32*(4817+1))
  37|         need(b[:32]==h(wire([RUN,GRANT,self.seed,self.pid,self.rows,vars(pin(self.seed))])))
  38|         self.checked=True
  39|         return SimpleNamespace(seed=self.seed,ordered_keys=self.rows,pins=pin(self.seed),
  40|             h_trajectory_digests=[b[i:i+32].hex() for i in range(32,len(b),32)])
  41|     def authorize_device_once(self):
  42|         s=self.site
  43|         need(not self.released and s.ready and len(s.completed)==SEEDS.index(self.seed))
  44|         need(s.current_identity(self)==self.ref and cpu(self.pid) and s.device_clear())
  45|         self.released=True
  46|         hp07_fd.release(self,ticket(self.seed,self.ref))
  47|         self.ctl.shutdown(1)
  48|     def reconcile_terminal(self,digest,expected_exit):
  49|         b=exact(self.ctl,128)
  50|         need(self.released and b[:32].hex()==digest and self.ctl.recv(1)==b'')
  51|         self.ctl.close()
  52|         pid,status=self.site.wait_record(self.seed,self.pid,"terminal")
  53|         self.reaped=True
  54|         need(pid==self.pid and os.WIFEXITED(status) and os.WEXITSTATUS(status)==expected_exit==0)
  55|         self.site.completed[self.seed]=dict(process=self.ref,exit=0,raw_wait=status,
  56|             stream=digest,summary=b[32:64].hex(),weight=b[64:96].hex(),environment=b[96:].hex())
  57|         return True
  58| class Workers:
  59|     # A full seed has no intermediate trajectory frames. Use EOF, child exit or operator stop.
  60|     approved_timeout=None
  61|     def register_pair(self,seed,parent,remote):
  62|         need(seed==SEEDS[len(self.tasks)])
  63|         self.sockets[seed]=(link(parent),link(remote))
  64|     def start_projected_cpu(self,child,seed,remote,pack):
  65|         need(len(os.listdir('/proc/self/task'))==1 and 'torch.cuda' not in sys.modules)
  66|         a,b=socket.socketpair()
  67|         peer=(link(remote),link(b))
  68|         roster=list(pack.authorised_roster)
  69|         pid=os.fork()
  70|         if pid==0:
  71|             try:
  72|                 a.close()
  73|                 # Close other control/data channels, including the parent socket of this pair.
  74|                 for t in self.tasks.values():t.ctl.close()
  75|                 for parent,_ in self.sockets.values():os.close(parent[0])
  76|                 os.close(self.counter.fd)
  77|                 if self.staging is not None:self.staging.leave()
  78|                 self.tasks.clear()
  79|                 self.seed,self.sock,self.ctl,self.pack=seed,remote,b,pack
  80|                 self.active=False
  81|                 self.child_pid=os.getpid()
  82|                 self.born=int(Path('/proc/self/stat').read_text().rsplit(')',1)[-1].split()[19])
  83|                 child(self,seed,remote)
  84|                 b.close();remote.close()
  85|             except BaseException as exc:
  86|                 try:self.fault_location(exc,seed)
  87|                 finally:os._exit(81)
  88|             os._exit(0)
  89|         b.close()
  90|         try:
  91|             proc=Task(self,seed,pid,a,peer,roster)
  92|             self.tasks[seed]=proc
  93|             return proc
  94|         except BaseException as exc:
  95|             self.fault_location(exc)
  96|             try:os.kill(pid,signal.SIGKILL)
  97|             except ProcessLookupError:pass
  98|             self.wait_record(seed,pid,"setup-cleanup");raise
  99|     def stop(self):
 100|         for t in self.tasks.values():
 101|             if not t.reaped:
 102|                 try:os.kill(t.pid,signal.SIGKILL)
 103|                 except ProcessLookupError:pass
 104|                 self.wait_record(t.seed,t.pid,"stop-cleanup");t.reaped=True
 105|     def current_identity(self,t):
 106|         return snap(t.pid,t.seed,*t.peer,self.fd,self.tree,self.domain)
 107|     def initial_identity(self,s,g):
 108|         need(g==GRANT);return self.tasks[s].ref
 109|     def approved(self,r):
 110|         return r==self.tasks[r['seed']].ref and r['host']==self.record['host'] and r['uid']==self.record['uid']
 111|     def channel_matches(self,ch,t,r):
 112|         return link(ch)==self.sockets[t.seed][0] and r['channel'][0]==self.sockets[t.seed][1]
 113|     def cpu_only_since_start(self,r):return not self.tasks[r['seed']].released and cpu(r['pid'])
 114|     def checked_once(self,s):return self.tasks[s].checked
 115|     def historical_receipts_same_grant(self,seeds):
 116|         return tuple(self.tasks)==tuple(seeds)==SEEDS and all(t.checked and t.ref['grant']==GRANT for t in self.tasks.values())
 117|     def confirm_isolated_cpu_child(self,r,s,sock):
 118|         return r==RUN and s==self.seed and sock is self.sock and os.getppid()==self.parent_pid and not self.active
 119|     @contextmanager
 120|     def take_isolated_projection(self,r,s):
 121|         need(r==RUN and self.seed==s and self.pack is not None)
 122|         pack,self.pack=self.pack,None
 123|         yield pack
 124|     def verify_private_projection(self,s,p):
 125|         return p.pin==pin(s) and self.seed==s and self.child_pid==os.getpid() and not self.active
 126|     def report_cpu_match_and_block(self,s,rows,historical):
 127|         need(len(rows)==len(historical)==4817 and s==self.seed and not self.active)
 128|         self.ctl.sendall(h(wire([RUN,GRANT,s,os.getpid(),rows,vars(pin(s))]))+bytes.fromhex(''.join(historical)))
 129|         self.lease_token=ticket(s,dict(pid=os.getpid(),birth=self.born))
 130|         self.device_link=hp07_fd.accept(self.ctl,self.lease_token)
 131|         self.active=True
 132|         self.counter=Counter(self.fd,s)
 133|     def require_active_gpu0_lease(self,r,g,s):
 134|         return r==RUN and self.verify_barrier_and_device_lease(s,g)
 135|     def verify_barrier_and_device_lease(self,s,g):
 136|         return self.active and g==GRANT and s==self.seed and os.getpid()==self.child_pid and os.getppid()==self.parent_pid
 137|     def exclusive_index_directory(self,s):
 138|         need(self.verify_barrier_and_device_lease(s,GRANT));return self.fd
 139|     def seal_child_summary(self,s,terminal,expected,private_reducer):
 140|         need(self.verify_barrier_and_device_lease(s,GRANT) and private_reducer.dest.done)
 141|         need(self.pid_checks==2 and self.device_link.fileno()==-1)
 142|         self.ctl.sendall(bytes.fromhex(terminal+private_reducer.dest.receipt+self.counter.close()+self.envdigest))
 143|         self.ctl.shutdown(1)
 144| 
 145| 
 146|     def wait_record(self,seed,pid,phase):
 147|         # Original wait exactly once. Cleanup may observe natural exit or signal.
 148|         child,status=os.waitpid(pid,0)
 149|         at=time.monotonic_ns()
 150|         try:
 151|             slot=SEEDS.index(seed)+1
 152|             put(self.fd,'child%d.wait'%slot,wire([phase,child,status,at]))
 153|         except BaseException:
 154|             if phase=='terminal':
 155|                 self.tasks[seed].reaped=True
 156|                 raise
 157|         return child,status
 158| 
 159|     def fault_location(self,exc,seed=None):
 160|         # First observation per process. Compare monotonic timestamps within this boot.
 161|         try:
 162|             at=time.monotonic_ns()
 163|             if getattr(self,'_failure_seen',False):return
 164|             self._failure_seen=True
 165|             role='parent' if seed is None else 'child%d'%(SEEDS.index(seed)+1)
 166|             category=next((k.__name__ for k in (MemoryError,TimeoutError,PermissionError,
 167|                 FileNotFoundError,ConnectionError,OSError,AssertionError,AttributeError,
 168|                 ImportError,KeyError,IndexError,TypeError,ValueError,RuntimeError,
 169|                 OverflowError,ArithmeticError) if isinstance(exc,k)),'other')
 170|             stage='dispatch' if seed is None else 'worker'
 171|             code='unknown'
 172|             line=0
 173|             units={str(self.base/k):k for k in self.files if k.endswith('.py')}
 174|             tb=exc.__traceback__
 175|             while tb is not None:
 176|                 c=tb.tb_frame.f_code
 177|                 if c.co_filename in units and c.co_name not in ('need','require','check'):
 178|                     code=units[c.co_filename]
 179|                     line=tb.tb_lineno
 180|                     stage={'project_seed':'projection','take':'combo','start_projected_cpu':'fork',
 181|                            'preflight_result':'cpu-receive','take_one_projection':'cpu-projection',
 182|                            'preflight':'cpu-check','report_cpu_match_and_block':'cpu-reply',
 183|                            'barrier':'barrier','confirm_all_three_historical_checks':'cpu-close',
 184|                            'authorize_device_once':'device','checked_model':'model',
 185|                            'commit_restricted_summary_only':'close'}.get(c.co_name,stage)
 186|                 tb=tb.tb_next
 187|             put(self.fd,role+'.fault',wire([at,stage,code,line,category]))
 188|         except BaseException:
 189|             pass
 190| 
 191|     def private_first(self,flags):
 192|         # Only split29's fixed Boolean tree. First failure in this child, private root only.
 193|         def boolean(x):
 194|             if type(x) is dict:return all(boolean(v) for v in x.values())
 195|             if type(x) is tuple:return all(boolean(v) for v in x)
 196|             return type(x) is bool
 197|         need(os.getpid()==self.child_pid and os.getppid()==self.parent_pid and not self.active)
 198|         need(boolean(flags))
 199|         put(self.fd,'child%d.split'%(SEEDS.index(self.seed)+1),wire(flags))
```

### guest: cl1307_hp_heldout/parent_r2.py

```python
   1| """HP07-a05 in-domain parent adapter. No standalone entry, grant creation or test mode.
   2| The site controller must attest the entire import tree before importing this module.
   3| """
   4| from contextlib import contextmanager
   5| from types import SimpleNamespace, MappingProxyType as frozen
   6| import numpy as np
   7| from cl1306_keyan10.auto.core import interface, reducer, runner, transport
   8| from cl1306_keyan10.auto.core.bounds import SEEDS
   9| from cl1306_keyan10.auto.core.pair import need
  10| from cl1307_hp_combo import combo
  11| from cl1307_keyan10.hp.join import Origin
  12| from cl1307_keyan10.hp.ledger import pin as counter_pin
  13| from cl1307_keyan10.hp.receipt import Restricted
  14| from . import sources, weights
  15| from .sources import RUN, SCOPE, COUNT, digest
  16| from .pins import CORE, DEPS, PINS
  17| 
  18| COMBO = frozen({'combo.py':'fc9ca1969f5bdb526743ee214a4d7d7dd6d74f068b148b99b7137f2e2eaca58d',
  19|                 'origin_r5.py':'2e083f3726713985d322e5d6f7f0d0b29d6871dac17af1d60e995a64cc95c6fc'})
  20| 
  21| 
  22| def modules(site):
  23|     loaded = site.verified_modules(CORE,DEPS,COMBO)
  24|     m = combo.bind_modules(loaded)
  25|     m.COM,m.CB = loaded['cl131.common'],loaded['cl131.cache_build']
  26|     m.FV,m.LH = loaded['cl162.features_v1'],loaded['load_heldout']
  27|     m.MA = loaded['cl131.model_adapter']
  28|     need(m.LED.CB is m.CB and m.COM.AGENT_FIELDS==m.LED.AGENT_FIELDS)
  29|     need(m.MA.top1 is m.LED.top1 and m.COM.K==m.FV.K==14)
  30|     return m
  31| 
  32| 
  33| def pin_scope(site, seed):
  34|     pin = site.approved_input_pins(seed)
  35|     need(type(pin) is combo.Pin and pin.seed==seed and pin.grant==site.grant)
  36|     need(pin==counter_pin(seed))
  37|     p = PINS[seed]
  38|     need(pin.a1_sha256==p['a1'] and pin.checkpoint_sha256==p['checkpoint_sha256'])
  39|     need(pin.config_fingerprint==p['config'])
  40|     return pin
  41| 
  42| 
  43| def project_seed(source,m,io1,seed,ws):
  44|     rows,header = sources.ledger_index(m,io1,seed,ws)
  45|     singles = [sources.single(m,io1,seed,w,rows[w.key]) for w in ws]
  46|     s,n6 = sources.decisions(io1,seed,rows,ws)
  47|     for i,(h,_) in enumerate(singles):
  48|         if s['acted'][i]:
  49|             need(h['a_type'][s['ungated_row'][i]]==m.C.A_REP)
  50|     a,cols,fit_cols = sources.coefficients(m,io1,seed)
  51|     projected,checks,companions = source.attach(seed,m,ws,singles,(s,n6),PINS[seed]['a1'])
  52|     need(len(checks)==len(projected)==COUNT)
  53|     for i,w in enumerate(projected):
  54|         # Parent hashes the original final predictions independently of CPU reconstruction.
  55|         final = w.hist['final']
  56|         ref = {'N6':n6['output'][i],'S':s['output'][i],**{k:w.hist['output_%d'%k] for k in (2,3,5)}}
  57|         encoded = transport.encode(ref)
  58|         need(encoded==transport.encode(final) and digest(encoded)==checks[w.key])
  59|     return (SimpleNamespace(windows=tuple(projected),coefficients=a,f0_columns=cols,
  60|               bound_f0_columns=fit_cols,authorised_roster=list(source.inputs.roster),
  61|               anchor_speed=frozen({w.key:w.speed for w in ws}),grant=source.inputs.pins[seed].grant,
  62|               header=header,companions=frozen(companions),pin=source.inputs.pins[seed]), frozen(checks))
  63| 
  64| 
  65| class Guard:
  66|     """Bound only inside a fresh authenticated seed process, with a single projection."""
  67|     def __init__(self,site,seed):
  68|         self.site,self.seed = site,seed
  69|         self.taken = self.used = self.barrier = self.leased = False
  70| 
  71|     @contextmanager
  72|     def take_one_projection(self,seed):
  73|         need(seed==self.seed and not self.taken)
  74|         self.taken = True
  75|         with self.site.take_isolated_projection(RUN,seed) as pack:
  76|             need(pack.pin==pin_scope(self.site,seed) and pack.grant==self.site.grant)
  77|             need(all(w.system==seed for w in pack.windows))
  78|             self.pack = pack
  79|             pack.modules = modules(self.site)
  80|             pack.validate_bytes_and_model_pins = self.validate
  81|             # No index is created during H. Install the actual reducer after the lease.
  82|             yield pack
  83|         self.pack = None
  84| 
  85|     def validate(self):
  86|         p = self.pack
  87|         for w in p.windows:
  88|             for a in (*w.cache.values(),*w.single.values()):
  89|                 need(type(a) is np.ndarray and not a.flags.writeable)
  90|         need(all(not a.flags.writeable for a in p.coefficients.values()))
  91|         return self.site.verify_private_projection(self.seed,p)
  92| 
  93|     def report_cpu_match_and_block(self,seed,rows,historical):
  94|         need(seed==self.seed and self.taken and not self.barrier)
  95|         self.site.report_cpu_match_and_block(seed,rows,historical)
  96|         self.barrier = True
  97| 
  98|     def verify_barrier_and_device_lease(self,seed,grant):
  99|         need(self.barrier and not self.leased and seed==self.seed and grant==self.site.grant)
 100|         need(self.site.verify_barrier_and_device_lease(seed,grant) is True)
 101|         self.leased = True
 102|         pack = self.pack
 103|         dest = Restricted(self.site.exclusive_index_directory(seed),seed,grant,pack.windows,pack.companions)
 104|         pack.private_reducer = reducer.Reducer(seed,pack.authorised_roster,dest)
 105|         return True
 106| 
 107|     @contextmanager
 108|     def checked_model(self,seed):
 109|         need(seed==self.seed and self.leased and not self.used)
 110|         self.used = True
 111|         p = self.pack
 112|         ad = weights.load(self.site,p.modules,p.pin,p.header)
 113|         yield ad
 114|         need(self.site.record_model_completion(seed,ad.identity,ad.calls,ad.items) is True)
 115| 
 116|     def attest_runtime(self,seed,ad):
 117|         return self.site.attest_runtime(seed,ad)
 118| 
 119|     def verify_frozen_runtime(self,seed,ad):
 120|         return self.site.verify_frozen_runtime(seed,ad)
 121| 
 122|     def seal_child_summary(self,seed,terminal,expected,private_reducer):
 123|         need(private_reducer is self.pack.private_reducer and private_reducer.dest.done)
 124|         self.site.seal_child_summary(seed,terminal,expected,private_reducer)
 125| 
 126| 
 127| def isolated_child(site,seed,sock):
 128|     need(seed in SEEDS and site.confirm_isolated_cpu_child(RUN,seed,sock) is True)
 129|     runner.child(Guard(site,seed),seed,sock)
 130| 
 131| 
 132| class Run:
 133|     """Delegate process, receipt, resource and barrier operations to the real supervisor."""
 134|     def __init__(self,site):
 135|         self.site = site
 136|         need(site.run_id==RUN and site.scope==SCOPE)
 137|         need(site.owner_grant_and_counter_committed() is True and site.quarantine_ready() is True)
 138|         need(site.pair_and_history_admitted(RUN,SEEDS) is True)
 139|         need(site.supervised_parent_tree_pinned() is True and site.evaluate_or_reopen_enabled() is False)
 140|         need(site.verified_bytes_policy_bound() is True and site.cpu_memory_budget_proven() is True)
 141|         need(site.isolation_and_restricted_exit_proven() is True)
 142|         need(site.bind_sources_without_reopen() is True)
 143|         self.m = modules(site)
 144|         self.pins = {s:pin_scope(site,s) for s in SEEDS}
 145|         self.io1 = sources.Once(site,self.m.COM,'H')
 146|         self.ws,self.triple = sources.shared(self.m,self.io1)
 147|         if site.staging is not None:site.staging.shared(self.triple,self.ws)
 148|         self.checks = {}
 149|         self.source = None
 150| 
 151|     def __getattr__(self,key):
 152|         return getattr(self.site,key)
 153| 
 154|     def primary_roster(self):
 155|         return self.triple[1]
 156| 
 157|     def independent_roster(self):
 158|         return tuple(r[:3] for r in self.triple[2])
 159| 
 160|     def verified_three_roster_sources(self):
 161|         return self.triple
 162| 
 163|     def bind_sources_without_reopen(self):
 164|         return self.site.same_bound_sources(self.grant)
 165| 
 166|     def approved_input_pins(self,seed):
 167|         return self.pins[seed]
 168| 
 169|     def h_checks(self,seed):
 170|         return self.checks[seed]
 171| 
 172|     def start_cpu_only(self,child,seed,remote,project):
 173|         need(child is runner.child and project is interface.project and seed not in self.checks)
 174|         need(seed==SEEDS[len(self.checks)])
 175|         if self.source is None:
 176|             self.source = Origin(self.site,self.m.COM,self.grant,self.primary_roster(),self.pins)
 177|         pack,checks = project_seed(self.source,self.m,self.io1,seed,self.ws)
 178|         if self.site.staging is not None:self.site.staging.seed(seed,pack,checks)
 179|         self.checks[seed] = checks
 180|         return self.site.start_projected_cpu(isolated_child,seed,remote,pack)
 181| 
 182| 
 183| class Authority:
 184|     def __init__(self,control):
 185|         self.control = control
 186| 
 187|     @contextmanager
 188|     def consumed_scope(self,scope):
 189|         need(scope==SCOPE)
 190|         with self.control.consumed_scope(scope) as site:
 191|             run = Run(site)
 192|             yield run
 193|             need(set(run.checks)==set(SEEDS)==run.source.inputs.taken and not run.source.inputs.failed)
 194|             need(site.close_projection_lifetime(RUN) is True)
 195| 
 196| 
 197| def execute(control):
 198|     """Called once by the signed supervisor. No direct path, token or CLI overrides."""
 199|     runner.execute(Authority(control))
```

### guest: entry.py

```python
   1| """Original operator only. Use -I -B. The PC and operator authenticate both ledgers
   2| and bind the actual invocation. No fallback grant. Fresh original domain only."""
   3| import sys,os,json,resource,hashlib,stat
   4| from pathlib import Path
   5| def check(b):
   6|     if not b:raise RuntimeError('LOCK')
   7| def read(p,d):
   8|     check(p.resolve(strict=True)==p and p.is_file())
   9|     data=p.read_bytes()
  10|     check(hashlib.sha256(data).hexdigest()==d)
  11|     return json.loads(data)
  12| def main():
  13|     check(sys.flags.isolated and not sys.flags.optimize and sys.dont_write_bytecode)
  14|     check(len(sys.argv)==3)
  15|     base=Path(__file__).resolve().parent
  16|     st=base.stat()
  17|     check(st.st_uid==os.geteuid()!=0 and stat.S_IMODE(st.st_mode)==0o700)
  18|     files=read(base/'files.json',sys.argv[1])
  19|     record=read(base/'admission.json',sys.argv[2])
  20|     check(record['entry']==str(base) and record['manifest']==sys.argv[1] and record['run']=='HP07-a05')
  21|     check({str(p.relative_to(base)) for p in base.rglob('*') if not p.is_dir()}==set(files)|{'files.json','admission.json'})
  22|     for rel,d in files.items():
  23|         p=base/rel
  24|         check(p.resolve(strict=True)==p and base in p.parents and stat.S_ISREG(p.stat().st_mode))
  25|         check(hashlib.sha256(p.read_bytes()).hexdigest()==d)
  26|     sys.path.insert(0,str(base))
  27|     import hp07_fd
  28|     hp07_fd.attach(control_fd,record,sys.argv[2])
  29|     from cl1307_keyan10.hp.controller import execute
  30|     proof=execute(record,base,files)
  31|     check(len(bytes.fromhex(proof))==32)
  32|     return ('HP07-a05 PENDING_PC '+proof+'\n').encode()
  33| if __name__=='__main__':
  34|     os.umask(0o077);resource.setrlimit(resource.RLIMIT_CORE,(0,0))
  35|     control_fd=os.dup(0)
  36|     out=os.dup(1)
  37|     os.register_at_fork(after_in_child=lambda:os.close(out))
  38|     with open(os.devnull,'rb+') as f:
  39|         for n in (0,1,2):os.dup2(f.fileno(),n)
  40|     try:
  41|         b=main();check(os.write(out,b)==len(b))
  42|     except BaseException as exc:
  43|         # Only a fixed pre-controller location. No exception message or values.
  44|         try:
  45|             tb=exc.__traceback__
  46|             where=None
  47|             while tb is not None:
  48|                 code=tb.tb_frame.f_code
  49|                 if code is main.__code__:
  50|                     if tb.tb_lineno>28:break
  51|                     where=('entry',tb.tb_lineno)
  52|                 elif where and code.co_filename==str(Path(__file__).parent/'hp07_fd.py') and code.co_name in ('attach','mounts','history','born'):
  53|                     where=('bridge',tb.tb_lineno)
  54|                 tb=tb.tb_next
  55|             else:
  56|                 if where:
  57|                     os.write(out,('PRE %s %d'%where).encode('ascii'))
  58|         finally:os._exit(80)
  59|     os._exit(0)
```

### host: cl1312_hp_origin/origin_outer.py

```python
   1| """Source for the existing 241 operator. No CLI, connection, ticket creation or retry.
   2| This library is outside the reviewed 50. The trusted caller authenticates the site
   3| binding independently of admission and keeps the original domain active throughout.
   4| The existing operator owns bwrap and the sole temporary control channel.
   5| """
   6| import hashlib
   7| import io
   8| import json
   9| import os
  10| from pathlib import Path
  11| import re
  12| import socket
  13| import stat
  14| import subprocess
  15| import sys
  16| import time
  17| import zipfile
  18| 
  19| RUN='HP07-a05'
  20| HOME=Path('/home/USERX/cl131/cl1005_multiobj/heldout')
  21| CODE=HOME/'HP07-a05.code'
  22| BASE=HOME/'pair1303_a05'
  23| PY='/mnt/evo/USERX/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
  24| MANIFEST='4205355ff4238896948fec31ebf2f8f161ad9190fbdb592888e508239cda7f9d'
  25| TREE='a224975dff9ebe7c4e5ef3f89b4a14e1936a1cf6a9c2be748bb0d797e679369e'
  26| OBJECTS='972992bd15dfe7d9ddc016853db5f8ec2da56fe6fcb0204076ff1c01e36642ef'
  27| BUNDLE='c62f1cab7be1ff4dd572e7f9367518ed642be9865cae4216da529b1bb0b78762'
  28| LINK='6e559df885ca4995891ffb78ff1fe8f92cba0276fef58719eefb41b5b5783af3'
  29| GRANT='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
  30| REQUEST='12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672'
  31| REVIEWS=['e32966df65da021864d2828f156dfeb4e8f59b435861e186f20fb56cf2c62485',
  32|          'c9e5cfeaf6bcc8a7168a962d78fbefa6e25d830e3e0a854cb11c8097eed92d96',
  33|          'db8ff696a2d90b56a193d62da53a892664e5f72d65c9990e8508de1f46f4ffae']
  34| EVIDENCE={'technical_review','pc_prelog','origin_admission','mtr_accept_release',
  35|           'bytes_decision','lifetime_decision','original_domain'}
  36| PLANNED=set('models_cpu cpu_scratch ipc_extra unpack_peak libs_and_sandbox features_policy '
  37|             'plan_objects digest_work parent_recompute other_and_reserve'.split())
  38| BUDGET={'planned':PLANNED, 'cpu_h':{'6','7','8'},'process_allowance':{'6','7','8'},
  39|         'gpu':{'model','contexts','workspace','inputs_outputs','reserve'}}
  40| ENV={'PATH':str(Path(PY).parent)+':/usr/bin:/bin','LANG':'C.UTF-8','HOME':'/tmp',
  41|      'TMPDIR':'/tmp','TORCHINDUCTOR_CACHE_DIR':'/tmp/torchinductor','XDG_CACHE_HOME':'/tmp/xdg','TORCH_HOME':'/tmp/torch','MPLCONFIGDIR':'/tmp/mpl',
  42|      'OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1',
  43|      'CUDA_VISIBLE_DEVICES':'0','CUDA_DEVICE_ORDER':'PCI_BUS_ID','CUBLAS_WORKSPACE_CONFIG':':4096:8'}
  44| def need(x):
  45|     if not x: raise RuntimeError('HOLD')
  46| def sha(data):
  47|     return hashlib.sha256(data).hexdigest()
  48| def wire(o):
  49|     return (json.dumps(o,separators=(',',':'),allow_nan=False)+'\n').encode()
  50| def unique(pairs):
  51|     d=dict(pairs)
  52|     need(len(d)==len(pairs))
  53|     return d
  54| def decode(data):
  55|     return json.loads(data,object_pairs_hook=unique)
  56| def digest(x):
  57|     need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and int(x,16)>0)
  58| def positive(x):
  59|     need(type(x) is int and x>0)
  60| def budget(b,quota):
  61|     need(set(b)==set(BUDGET))
  62|     for k,fields in BUDGET.items():
  63|         need(set(b[k])==fields)
  64|         for v in b[k].values(): positive(v)
  65|     need(set(quota)=={'memory_headroom','gpu_headroom','disk_headroom','process_headroom'})
  66|     for k in ('memory_headroom','gpu_headroom','disk_headroom'): positive(quota[k])
  67|     need(set(quota['process_headroom'])==BUDGET['cpu_h'])
  68|     for s in b['cpu_h']:
  69|         cap=quota['process_headroom'][s]
  70|         positive(cap)
  71|         need(cap>=b['process_allowance'][s]>b['cpu_h'][s])
  72|     minimum=74832956439+sum(b['planned'].values())+sum(b['cpu_h'].values())
  73|     need(quota['memory_headroom']>minimum and quota['disk_headroom']>=2**31)
  74|     need(quota['gpu_headroom']>sum(b['gpu'].values()))
  75|     return minimum
  76| 
  77| LIFETIME_DECISION='d5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd'
  78| BYTES_DECISION='2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c'
  79| def binding(raw,site):
  80|     # site comes from the operator's verified records, never from the code archive
  81|     # or a self-declaration by the entry. Digests do not verify evidence semantics.
  82|     need(type(raw) is bytes and 0<len(raw)<=1048576)
  83|     need(site['target']=='241' and site['run']==RUN and site['reviews'][:3]==REVIEWS and len(site['reviews'])==4)
  84|     digest(site['reviews'][3])
  85|     need(site['reviews'][3] not in REVIEWS)
  86|     need(site['admission_sha256']==sha(raw) and site['manifest']==MANIFEST)
  87|     need(site['state']=='ACTIVE_ONCE' and site['objects_sha256']==OBJECTS)
  88|     for k in ('python_sha256','admission_sha256','quota_basis','runtime_basis','domain_basis'):
  89|         digest(site[k])
  90|     r=decode(raw)
  91|     fixed=dict(entry=str(CODE),manifest=MANIFEST,run=RUN,grant=GRANT,tree=TREE,
  92|                scope='AutoBot-unlabelled-pair-full-menu',authority=REQUEST,
  93|                python=PY,phases=['H','pair'],operations=['cpu_once','gpu0_once'])
  94|     need(set(r)==set(fixed)|{'host','uid','objects','evidence','python_sha256','budget'})
  95|     need(all(r[k]==v for k,v in fixed.items()))
  96|     positive(r['uid'])
  97|     need(all(r[k]==site[k] for k in ('host','uid','python_sha256','evidence','budget')))
  98|     need(set(r['evidence'])==EVIDENCE)
  99|     need(r['evidence']['lifetime_decision']==LIFETIME_DECISION)
 100|     need(r['evidence']['bytes_decision']==BYTES_DECISION)
 101|     for h in r['evidence'].values():digest(h)
 102|     need(sha(wire(r['objects']))==OBJECTS)
 103|     return budget(r['budget'],site['quota'])
 104| 
 105| def current(site):
 106|     need(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
 107|     need(os.getuid()==os.geteuid()==site['uid']!=0 and socket.gethostname()==site['host'])
 108|     need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==site['boot'])
 109|     for k in ('valid_from_ns','valid_until_ns'):positive(site[k])
 110|     need(site['valid_from_ns']<=time.time_ns()<site['valid_until_ns'])
 111| 
 112| def private(path):
 113|     need(path.resolve(strict=True)==path)
 114|     s=path.stat()
 115|     need(stat.S_ISDIR(s.st_mode) and s.st_uid==os.geteuid() and stat.S_IMODE(s.st_mode)==0o700)
 116| def syncdir(path):
 117|     fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
 118|     try:os.fsync(fd)
 119|     finally:os.close(fd)
 120| def put(path,data):
 121|     fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_NOFOLLOW|os.O_EXCL,0o400)
 122|     with os.fdopen(fd,'wb') as f:
 123|         need(f.write(data)==len(data))
 124|         f.flush()
 125|         os.fsync(f.fileno())
 126|     syncdir(path.parent)
 127| def private_prefix():
 128|     u='/usr/bin/unshare'
 129|     need(sha(Path(u).read_bytes())=='9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6')
 130|     return [u,'--user','--map-current-user','--mount','--propagation','private','--']
 131| 
 132| def check_payload(blob):
 133|     private_prefix()
 134|     need(type(blob) is bytes and sha(blob)==BUNDLE)
 135|     with zipfile.ZipFile(io.BytesIO(blob)) as z:
 136|         m=z.read('files.json')
 137|         need(sha(m)==MANIFEST)
 138|         files=decode(m)
 139|         need(len(files)==54 and sha(wire(sorted(files.items())))==TREE)
 140|         need(len(z.namelist())==55 and set(z.namelist())==set(files)|{'files.json'})
 141|         payload={'files.json':m}
 142|         for name,h in files.items():
 143|             need(re.fullmatch(r'[a-zA-Z0-9_./]+',name) and not name.startswith('/'))
 144|             need(not {'','.','..'}.intersection(name.split('/')))
 145|             data=z.read(name)
 146|             need(sha(data)==h)
 147|             payload[name]=data
 148|         return payload
 149| 
 150| def stage(blob,raw,site):
 151|     """Future installation under externally exclusive custody, never reuse a partial tree."""
 152|     binding(raw,site)
 153|     current(site)
 154|     payload=check_payload(blob)
 155|     payload['admission.json']=raw
 156|     private(HOME)
 157|     os.umask(0o077)
 158|     CODE.mkdir(mode=0o700)
 159|     syncdir(HOME)
 160|     # BASE can be an authenticated existing empty private root. Never create the run leaf.
 161|     if not os.path.lexists(BASE):
 162|         BASE.mkdir(mode=0o700)
 163|         syncdir(HOME)
 164|     private(BASE)
 165|     need(not any(BASE.iterdir()))
 166|     for name,data in payload.items():
 167|         p=CODE/name
 168|         p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
 169|         private(p.parent)
 170|         put(p,data)
 171|     for directory in sorted({a for name in payload for a in (CODE/name).parents
 172|                              if a==CODE or CODE in a.parents},key=lambda p:-len(p.parts)):
 173|         syncdir(directory)
 174|     return MANIFEST,sha(raw)
 175| 
 176| def live(raw,site):
 177|     minimum=binding(raw,site)
 178|     current(site)
 179|     private(CODE)
 180|     private(BASE)
 181|     need(not any(BASE.iterdir()))
 182|     exe=Path(PY).resolve(strict=True)
 183|     need(sha(exe.read_bytes())==site['python_sha256'])
 184|     need((CODE/'admission.json').read_bytes()==raw)
 185|     manifest=(CODE/'files.json').read_bytes()
 186|     need(sha(manifest)==MANIFEST)
 187|     for rel,h in decode(manifest).items():
 188|         path=CODE/rel
 189|         need(path.resolve(strict=True)==path and CODE in path.parents)
 190|         st=path.stat()
 191|         need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.geteuid())
 192|         need(sha(path.read_bytes())==h)
 193|     # Read-only mounts and scratch are checked in entry and by the outer via procfs.
 194|     avail=next(int(x.split()[1])*1024 for x in Path('/proc/meminfo').read_text().splitlines()
 195|                if x.startswith('MemAvailable:'))
 196|     disk=os.statvfs(BASE)
 197|     need(avail>minimum and disk.f_bavail*disk.f_frsize>=2**31)
 198|     current(site)
 199| 
 200| def bind_projection(raw,fields):
 201|     """HP07-a05. After the first lease record: if the guest committed a projection, bind it to
 202|     cpu.closed in one host record. Never raises; an absent projection leaves no record."""
 203|     try:
 204|         def take(path,limit):
 205|             with os.fdopen(os.open(path,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
 206|                 st=os.fstat(f.fileno())
 207|                 need(st.st_uid==os.geteuid() and st.st_nlink==1 and stat.S_ISREG(st.st_mode))
 208|                 need(path.resolve(strict=True)==path and 0<st.st_size<=limit)
 209|                 v=f.read(st.st_size+1)
 210|                 need(len(v)==st.st_size and os.path.samestat(st,path.lstat()) and os.fstat(f.fileno()).st_ctime_ns==st.st_ctime_ns)
 211|                 return v
 212|         domain=BASE/RUN
 213|         private(domain);private(domain/'projection')
 214|         manifest=take(domain/'projection'/'committed',32<<20)
 215|         ver,identity,history,closed,index=decode(manifest)
 216|         need(ver=='HP07-projection-v1' and identity==sha(raw))
 217|         need(set(index)=={'shared','20261006','20261007','20261008'})
 218|         cpu=take(domain/'cpu.closed',8192)
 219|         need(closed==sha(cpu) and history==fields[3]==decode(cpu)[0])
 220|         put(BASE/(RUN+'.projection'),wire([RUN,identity,history,closed,sha(manifest)]))
 221|         return True
 222|     except Exception:
 223|         return False
 224| 
 225| def invoke(raw,site):
 226|     """Original operator, outside the guest. All exceptions lock this number."""
 227|     import resource,types,socket
 228|     live(raw,site)
 229|     resource.setrlimit(resource.RLIMIT_CORE,(0,0))
 230|     os.umask(0o077)
 231|     # Exclusive original-domain latch. The controller creates BASE/RUN itself.
 232|     put(BASE/(RUN+'.start'),wire([RUN,MANIFEST,sha(raw),os.getpid(),time.time_ns()]))
 233|     argv=[PY,'-I','-B',str(CODE/'entry.py'),MANIFEST,sha(raw)]
 234|     current(site)
 235|     data=(CODE/'hp07_fd.py').read_bytes()
 236|     need(sha(data)==LINK)
 237|     bridge=types.ModuleType('hp07_fd')
 238|     exec(compile(data,'hp07_fd.py','exec',dont_inherit=True),bridge.__dict__)
 239|     record=decode(raw)
 240|     args=private_prefix()+bridge.sandbox(record,ENV,argv)
 241|     def event(name,fields):
 242|         put(BASE/(RUN+'.'+name),wire([RUN,sha(raw),time.time_ns(),fields]))
 243|         if name=='lease20261006':bind_projection(raw,fields)
 244|     host,peer=bridge.channel()
 245|     current(site)
 246|     with host,peer,subprocess.Popen(args,stdin=peer,stdout=subprocess.PIPE,
 247|                           stderr=subprocess.DEVNULL,cwd='/',env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},
 248|                           close_fds=True,shell=False,umask=0o077) as proc:
 249|         peer.close()
 250|         parent=None
 251|         host_line=0
 252|         try:
 253|             parent=bridge.supervise(host,record,sha(raw),event)
 254|         except BaseException as exc:
 255|             tb=exc.__traceback__
 256|             while tb is not None:
 257|                 code=tb.tb_frame.f_code
 258|                 if code.co_filename=='hp07_fd.py' and code.co_name in ('supervise','receive','endpoint','mounts','born','history'):
 259|                     host_line=tb.tb_lineno
 260|                 tb=tb.tb_next
 261|             # Drop the one channel and preserve actual terminal status. No retry.
 262|             host.close()
 263|         buf=bytearray()
 264|         overflow=False
 265|         while True:
 266|             part=proc.stdout.read(256)
 267|             if not part:break
 268|             if len(buf)+len(part)>128:overflow=True
 269|             elif not overflow:buf.extend(part)
 270|         rc=proc.wait()
 271|         match=re.fullmatch(rb'HP07-a05 PENDING_PC ([0-9a-f]{64})\n',bytes(buf))
 272|         proof=match[1].decode('ascii') if parent is not None and rc==0 and match and not overflow else None
 273|         put(BASE/(RUN+'.exit'),wire([RUN,parent,proc.pid,rc,proof,time.time_ns()]))
 274|         if parent is None and rc==80:
 275|             loc=None if overflow else re.fullmatch(rb'PRE (entry|bridge) ([1-9][0-9]{0,2})',bytes(buf))
 276|             point=None if loc is None else [loc[1].decode('ascii'),int(loc[2])]
 277|             event('pre_failure',[host_line,point])
 278|     return dict(run=RUN,pid=parent,wrapper=proc.pid,exit=rc,status='PENDING_PC' if proof else 'LOCK',proof=proof)
```

### guest/host shared: hp07_fd.py from `def attach` to the end (a05 text, original line numbers)

```python
 148| def attach(fd,r,admission):
 149|     global control
 150|     control=socket.socket(fileno=fd)
 151|     need(control.type==socket.SOCK_SEQPACKET and control.family==socket.AF_UNIX)
 152|     os.register_at_fork(after_in_child=control.close)
 153|     need(r['entry']==CODE and sys.executable==PY and os.getuid()==os.geteuid()==r['uid']!=0)
 154|     for name in (CODE,BASE,'/tmp'):
 155|         st=os.stat(name,follow_symlinks=False)
 156|         need(stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.getuid())
 157|     for p in (PY,CODE,MODEL):need(os.statvfs(p).f_flag&os.ST_RDONLY)
 158|     need(h(Path('/proc/self/exe').read_bytes()).hex()==PYHASH)
 159|     view=mounts(r,Path('/proc/self/mountinfo').read_bytes())
 160|     b=HELLO.pack(os.getpid(),born(Path('/proc/self'))[1],os.getuid(),view,bytes.fromhex(admission))
 161|     need(control.send(b)==len(b) and control.recv(33)==h(b))
 162| def release(task,token):
 163|     s=task.site
 164|     need(s.ready and s.historical_receipts_same_grant(SEEDS) and s.counter.fd is None)
 165|     need(tuple(s.completed)==SEEDS[:SEEDS.index(task.seed)] and task.checked and task.released)
 166|     need(s.current_identity(task)==task.ref)
 167|     b=AUTH.pack(task.seed,task.pid,task.ref['birth'],bytes.fromhex(s.history),token)
 168|     need(control.send(b)==len(b))
 169|     with socket.socket(fileno=take_fd(control,h(b))) as link:
 170|         send_fd(task.ctl,token,link.fileno())
 171| def accept(ctl,token):
 172|     s=socket.socket(fileno=take_fd(ctl,token))
 173|     need(s.type==socket.SOCK_SEQPACKET and ctl.recv(1)==b'')
 174|     return s
 175| 
 176| def claim(site,seed,ticket):
 177|     book=site.counter
 178|     need(site.active and site.seed==seed==book.seed and os.getpid()==site.child_pid)
 179|     need(ticket.book is book and ticket.authorized_before_open() and book.seq==book.total==1)
 180|     need(not getattr(site,'fd_requested',False))
 181|     site.fd_requested=True
 182|     request=b'W'+site.lease_token+book.chain
 183|     need(site.device_link.send(request)==len(request))
 184|     fd=take_fd(site.device_link,h(request))
 185|     try:
 186|         need(fcntl.fcntl(fd,fcntl.F_GETFL)&os.O_ACCMODE==os.O_RDONLY)
 187|         need(os.lseek(fd,0,os.SEEK_CUR)==0)
 188|         return fd
 189|     except BaseException:
 190|         os.close(fd);raise
 191| def attest(site):
 192|     i=getattr(site,'pid_checks',0)
 193|     need(i in (0,1) and site.fd_requested)
 194|     b=bytes([65+i])+site.lease_token
 195|     need(site.device_link.send(b)==len(b) and site.device_link.recv(33)==h(b))
 196|     site.pid_checks=i+1
 197|     if i==1:site.device_link.close()
 198|     return True
 199| 
 200| def gpu(pid):
 201|     def get(q):
 202|         return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+q,
 203|               '--format=csv,noheader,nounits'],env={'PATH':'/usr/bin:/bin','LANG':'C'},
 204|               stdin=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=40).decode().strip()
 205|     need(get('gpu=uuid')==GPU and get('compute-apps=pid')==('' if pid is None else str(pid)))
 206| 
 207| def deliver(ch,request,path,seen):
 208|     # Path selected from the authenticated operator record, never from a socket.
 209|     with ExitStack() as stack:
 210|         def hold(name,parent,extra):
 211|             fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|extra,dir_fd=parent)
 212|             stack.callback(os.close,fd)
 213|             return fd
 214|         d=hold('/',None,os.O_DIRECTORY)
 215|         parts=path.split('/')[1:]
 216|         for x in parts[:-1]:d=hold(x,d,os.O_DIRECTORY)
 217|         fd=hold(parts[-1],d,os.O_NONBLOCK)
 218|         st=os.fstat(fd)
 219|         key=st.st_dev,st.st_ino
 220|         need(stat.S_ISREG(st.st_mode) and st.st_uid==os.geteuid() and key not in seen)
 221|         seen.add(key)
 222|         send_fd(ch,h(request),fd)
 223| 
 224| def supervise(host,r,admission,record):
 225|     """Synchronous part of the original outer process. No daemon, thread or listener."""
 226|     parent,b=receive(host,HELLO.size)
 227|     local,birth,uid,view,ad=HELLO.unpack(b)
 228|     need(ad.hex()==admission and uid==os.geteuid()==r['uid'])
 229|     pp=endpoint(parent,local,birth)
 230|     raw=(pp/'mountinfo').read_bytes()
 231|     need(mounts(r,raw)==view)
 232|     record('bound',[parent,local,birth,h(raw).hex()])
 233|     need(host.send(h(b))==32)
 234|     seen=set()
 235|     weights=[row for row in r['objects'] if row[0]=='pair']
 236|     previous=None
 237|     for seed,row in zip(SEEDS,weights):
 238|         sender,msg=receive(host,AUTH.size)
 239|         number,child,born_at,history_digest,token=AUTH.unpack(msg)
 240|         need(sender==parent and number==seed and row[1]=='weight_%d'%seed and row[-1]==1)
 241|         need(history_digest!=bytes(32) and previous in (None,history_digest))
 242|         previous=history_digest
 243|         need(token==h(wire([r['run'],r['grant'],seed,child,born_at,'GPU0'])))
 244|         endpoint(parent,local,birth)
 245|         gpu(None)
 246|         record('lease%d'%seed,[parent,child,born_at,history_digest.hex()])
 247|         server,peer=channel()
 248|         with server:
 249|             with peer:send_fd(host,h(msg),peer.fileno())
 250|             pid,req=receive(server,65)
 251|             need(req[:33]==b'W'+token and req[33:]!=bytes(32))
 252|             endpoint(parent,local,birth)
 253|             endpoint(pid,child,born_at,parent)
 254|             record('claim%d'%seed,[parent,pid,child,born_at,req[33:].hex()])
 255|             deliver(server,req,row[2],seen)
 256|             for i in (0,1):
 257|                 worker,check=receive(server,33)
 258|                 need(worker==pid and check==bytes([65+i])+token)
 259|                 endpoint(pid,child,born_at,parent)
 260|                 gpu(pid)
 261|                 record('gpu%d_%d'%(seed,i),[pid,born_at,GPU])
 262|                 need(server.send(h(check))==32)
 263|             need(server.recv(1)==b'')
 264|     need(len(seen)==3 and host.recv(1)==b'')
 265|     return parent
```

## 3. Acceptance side: the block added to `parent29.fresh()` that checks the state a04 left behind

### previous05.inc (inserted before the live GPU/memory checks; `read`, `private`, `need`, `BASE`, `U` are defined in parent29.py)

```text
prior4=BASE/'HP07-a04.coord'
    private(prior4)
    need(set(os.listdir(prior4))=={'P','PA'})
    read(prior4/'P','006cb12807a50271fadecd5d93e436a57c0f31c25065fcdf3db374cd60966723')
    read(prior4/'PA','bda1198b49a7648d8e6c6c6f76d8fd4df321e0d94846af9c43bb5e99c5a90d77')
    read(BASE/'HP07-a04.slot24','5b1b01002a2e90b4a68a185ce67723453364f81375677bdb7b9f2d634e53356e')
    old4=BASE/'pair1303_a04'
    root4=old4/'HP07-a04'
    private(old4);private(root4)
    for name in ('HP07-a04.exit','HP07-a04.bound','HP07-a04/stop','HP07-a04/cpu.closed','HP07-a04.lease20261006'):
        p=old4/name
        st=p.lstat()
        need(st.st_uid==U and stat.S_ISREG(st.st_mode) and 0<st.st_size<=4096 and st.st_nlink==1 and p.resolve()==p)
        if name.endswith('.exit'):need(json.loads(p.read_bytes())[3]==80)
        if name.endswith('.bound'):
            v=json.loads(p.read_bytes())
            need(v[1]=='6306cebedb53ad9e097675ed74ad04bb6f215be8a565fbf54260e27824b24880' and v[3][0]==34327)
        need(p.lstat().st_ctime_ns==st.st_ctime_ns)
    need(not any(os.path.lexists(root4/x) for x in ('pending.pc','admin.closed')))
    need(not any(os.path.lexists(old4/('HP07-a04.'+k+str(i)+s)) for i in range(20261006,20261009) for k,s in [('lease',''),('claim',''),('gpu','_0'),('gpu','_1')] if (k,i)!=('lease',20261006)))
    need(not any(Path('/proc',str(pid)).exists() for pid in (33189,33197,33589,34327,297593,1076597,1125190)))
```

State a04 actually left on the host (read-only receipts, shortened):

```text
2026-12-19T14:41:13+08:00
H {'first.fd': True, 'cpu.closed': True, 'stop': True, 'admin.closed': False}
lease [True, False, False]
guest_exit 80
outer 1 2026-12-19T14:40:58+08:00 settled False
intent 2026-12-19T14:00:36.031048+08:00 4968
first.fd 2026-12-19T14:00:36.283056+08:00 169
H.events 2026-12-19T14:40:51.058600+08:00 5922785
cpu.closed 2026-12-19T14:40:51.143603+08:00 2016
stop 2026-12-19T14:40:56.508777+08:00 107
HP07-a04.start 2026-12-19T14:00:35.779040+08:00 173
HP07-a04.bound 2026-12-19T14:00:35.885043+08:00 186
HP07-a04.exit 2026-12-19T14:40:58.162831+08:00 52
HP07-a04.lease20261006 2026-12-19T14:40:51.377610+08:00 186
parent.fault 2026-12-19T14:40:54.962727+08:00 85
child1.fault 2026-12-19T14:40:53.912693+08:00 71
child1.wait 2026-12-19T14:40:54.993728+08:00 41
child2.wait 2026-12-19T14:40:56.002761+08:00 38
child3.wait 2026-12-19T14:40:56.465776+08:00 38
registry {'P': True, 'PA': True, 'CL253': False, 'origin': False, 'outer': False, 'durable': False, 'close': False}
bound_gpu [] other_count 0
gpu GPU-ID-X, 32135, 0 compute_processes 0
2026-12-19T14:41:13+08:00
2026-12-19T14:42:36+08:00
identity 5b1b01002a2e90b4a68a185ce67723453364f81375677bdb7b9f2d634e53356e 5b1b01002a2e90b4a68a185ce67723453364f81375677bdb7b9f2d634e53356e 006cb12807a50271fadecd5d93e436a57c0f31c25065fcdf3db374cd60966723 bda1198b49a7648d8e6c6c6f76d8fd4df321e0d94846af9c43bb5e99c5a90d77
exit 80 1 2026-12-19T14:40:58+08:00
retained_stop True settled False registry_close False cpu True admin False
20261006 lease_claim_gpu0_gpu1 [True, False, False, False]
20261007 lease_claim_gpu0_gpu1 [False, False, False, False]
20261008 lease_claim_gpu0_gpu1 [False, False, False, False]
pid_exists {33189: False, 33197: False, 33589: False, 34327: False, 297593: False, 1076597: False, 1125190: False}
tmux_bound False
home_lock_count 0
gpu GPU-ID-X, 32135, 0 compute_processes 0
MemAvailable:   123006636 kB
2026-12-19T14:42:36+08:00
```

## 4. Builder `make05.py` (PC side; builds the a05 archive from the a04 archive)

### make05.py

```python
   1| """PC only. Research 11, HP07-a05. Build the a05 bound archive from the a04 one.
   2| Never loads a candidate module, never issues a run.
   3| 
   4| Method = research 10's make04.py (a03 -> a04), written out in full:
   5|   1. rename HP07-a04 -> HP07-a05 and pair1303_a04 -> pair1303_a05 in every member;
   6|   2. the a05 edits (listed in EDITS below, each replacement counted);
   7|   3. every digest of a changed member that another member pins is carried forward,
   8|      and at the end no member may still hold the old digest of a changed member.
   9| 
  10| usage: python -I -B make05.py <T5> selftest   (no rename, no edit: must reproduce a04 byte for byte)
  11|        python -I -B make05.py <T5> build      (writes bound24_r2.zip, bindings.json, bound.diff)
  12| """
  13| import ast, difflib, hashlib, io, json, sys, zipfile
  14| from pathlib import Path
  15| 
  16| D = Path(__file__).resolve().parent
  17| T = Path(sys.argv[1])
  18| MODE = sys.argv[2]
  19| assert MODE in ('selftest', 'build')
  20| A4 = T / 'cl1329_hp_origin/a04'
  21| H = lambda b: hashlib.sha256(b).hexdigest()
  22| 
  23| 
  24| def put(n, b):
  25|     with (D / n).open('xb') as f:
  26|         f.write(b)
  27|     print(n, len(b), H(b))
  28| 
  29| 
  30| def dump(o):
  31|     return (json.dumps(o, indent=2) + '\n').encode()
  32| 
  33| 
  34| def readzip(b):
  35|     with zipfile.ZipFile(io.BytesIO(b)) as z:
  36|         assert len(set(z.namelist())) == len(z.namelist())
  37|         return {k: z.read(k) for k in z.namelist()}
  38| 
  39| 
  40| def pack(m):
  41|     b = io.BytesIO()
  42|     with zipfile.ZipFile(b, 'w') as z:
  43|         for n, raw in sorted(m.items()):
  44|             z.writestr(zipfile.ZipInfo(n), raw)
  45|     return b.getvalue()
  46| 
  47| 
  48| def edit(s, a, b):
  49|     assert s.count(a) == 1, (s.count(a), a)
  50|     return s.replace(a, b)
  51| 
  52| 
  53| def change(b):
  54|     if MODE == 'selftest':
  55|         return b
  56|     return b.replace(b'HP07-a04', b'HP07-a05').replace(b'pair1303_a04', b'pair1303_a05')
  57| 
  58| 
  59| def remap(b, m):
  60|     for k, v in m.items():
  61|         b = b.replace(k.encode(), v.encode())
  62|     return b
  63| 
  64| 
  65| def carry(old, new):
  66|     """Carry digests forward until nothing moves. old/new: name -> bytes, new may hold extra names."""
  67|     seen = {k: {H(old[k])} for k in old if k in new}
  68|     for rounds in range(12):
  69|         cur = {k: H(new[k]) for k in seen}
  70|         m = {p: cur[k] for k in seen for p in seen[k] if p != cur[k]}
  71|         nxt = {k: remap(x, m) if k.endswith('.py') else x for k, x in new.items()}
  72|         if nxt == new:
  73|             return new, rounds
  74|         for k in seen:
  75|             seen[k].add(cur[k])
  76|         new = nxt
  77|     raise AssertionError('digest carry did not settle')
  78| 
  79| 
  80| b = (A4 / 'bound24_r2.zip').read_bytes()
  81| assert H(b) == '0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
  82| z = readzip(b)
  83| B = 'cl1312_hp_origin/code_only.zip'
  84| F = 'cl1312_hp_origin/files.json'
  85| O = 'cl1312_hp_origin/origin_outer.py'
  86| v = readzip(z[B])
  87| u = {k: change(x) for k, x in v.items() if k != 'files.json'}
  88| assert len(z) == 22 and len(u) == 53
  89| 
  90| S = 'cl1307_keyan10/hp/controller.py'
  91| W = 'cl1307_keyan10/hp/workers.py'
  92| P = 'cl1307_hp_heldout/parent_r2.py'
  93| V = 'projection_vault.py'
  94| EDITS = []
  95| if MODE == 'build':
  96|     vault = (D.parent / 'vault/projection_vault.py').read_bytes()
  97|     assert H(vault) == 'cb5d7fda7c2e3a8ad0b2c52ce3855d9ce94cc86b4b8b6a83fcf685b2a1543277'
  98|     assert V not in u
  99|     u[V] = vault
 100|     # controller: one optional holder, made after the intent record, sealed inside the CPU close, released at the end
 101|     s = u[S].decode()
 102|     s = edit(s, "    grant=GRANT;scope=SCOPE;run_id=RUN\n",
 103|              "    grant=GRANT;scope=SCOPE;run_id=RUN\n    staging=None\n")
 104|     s = edit(s, "            self.counter=Counter(self.fd)\n",
 105|              "            try:\n"
 106|              "                # HP07-a05: optional projection save. Any failure here leaves the run as it was.\n"
 107|              "                if statv.f_bavail*statv.f_frsize>=100*2**30:\n"
 108|              "                    from projection_vault import Quiet\n"
 109|              "                    self.staging=Quiet(self.fd,sys.argv[2])\n"
 110|              "            except Exception:self.staging=None\n"
 111|              "            self.counter=Counter(self.fd)\n")
 112|     s = edit(s, "        put(self.fd,'cpu.closed',wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()]))\n",
 113|              "        cpu=wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()])\n"
 114|              "        if self.staging is not None:self.staging.confirm(self.history,sha(cpu))\n"
 115|              "        put(self.fd,'cpu.closed',cpu)\n")
 116|     s = edit(s, "        finally:os.close(self.fd)\n",
 117|              "        finally:\n"
 118|              "            if self.staging is not None:self.staging.drop()\n"
 119|              "            os.close(self.fd)\n")
 120|     u[S] = s.encode()
 121|     # workers: the forked child gives up its copy of the holder at once
 122|     s = u[W].decode()
 123|     s = edit(s, "                os.close(self.counter.fd)\n",
 124|              "                os.close(self.counter.fd)\n"
 125|              "                if self.staging is not None:self.staging.leave()\n")
 126|     u[W] = s.encode()
 127|     # parent: the two save points, both before the fork of the seed they belong to
 128|     s = u[P].decode()
 129|     s = edit(s, "        self.ws,self.triple = sources.shared(self.m,self.io1)\n",
 130|              "        self.ws,self.triple = sources.shared(self.m,self.io1)\n"
 131|              "        if site.staging is not None:site.staging.shared(self.triple,self.ws)\n")
 132|     s = edit(s, "        pack,checks = project_seed(self.source,self.m,self.io1,seed,self.ws)\n",
 133|              "        pack,checks = project_seed(self.source,self.m,self.io1,seed,self.ws)\n"
 134|              "        if self.site.staging is not None:self.site.staging.seed(seed,pack,checks)\n")
 135|     u[P] = s.encode()
 136|     EDITS += [S, W, P, V]
 137| 
 138| u, rounds = carry(v, u)
 139| print('guest carry rounds', rounds)
 140| files = {k: H(x) for k, x in sorted(u.items())}
 141| u['files.json'] = (json.dumps(files, indent=1) + '\n').encode()
 142| blob = pack(u)
 143| tree = H((json.dumps(sorted(files.items()), separators=(',', ':')) + '\n').encode())
 144| combo = 'cl1307_hp_combo/combo.py'
 145| spec = json.loads(z['projection.json'])
 146| projected = dict(MANIFEST=H(u['files.json']), TREE=tree, BUNDLE=H(blob), LINK=H(u['hp07_fd.py']),
 147|                  OBJECTS=spec['projected']['OBJECTS'], combo=H(u[combo]), parent=H(u[P]))
 148| mp = {spec['projected'][k]: x for k, x in projected.items()}
 149| plan = change(z['PLAN.tsv'])
 150| if MODE == 'build':
 151|     assert plan.count(b'HP07-a05') == 18 and b'HP07-a04' not in plan
 152| mp[H(z['PLAN.tsv'])] = H(plan)
 153| w = {k: remap(change(x), mp) if k.endswith('.py') else x for k, x in z.items()}
 154| w[B], w[F], w['PLAN.tsv'] = blob, u['files.json'], plan
 155| if MODE == 'build':
 156|     s = w[O].decode()
 157|     s = edit(s, "len(files)==53", "len(files)==54")
 158|     s = edit(s, "len(z.namelist())==54", "len(z.namelist())==55")
 159|     # cause of the a04 failure: torch 2.11 looks up the user name for its default cache folder
 160|     # when deterministic mode is switched on, and the sandbox has no such user. The folder is
 161|     # now named, inside the sandbox's private /tmp. No numeric effect (torch.compile is not used).
 162|     s = edit(s, "'TMPDIR':'/tmp',", "'TMPDIR':'/tmp','TORCHINDUCTOR_CACHE_DIR':'/tmp/torchinductor',")
 163|     s = edit(s, "def invoke(raw,site):\n",
 164|              "def bind_projection(raw,fields):\n"
 165|              "    \"\"\"HP07-a05. After the first lease record: if the guest committed a projection, bind it to\n"
 166|              "    cpu.closed in one host record. Never raises; an absent projection leaves no record.\"\"\"\n"
 167|              "    try:\n"
 168|              "        def take(path,limit):\n"
 169|              "            with os.fdopen(os.open(path,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:\n"
 170|              "                st=os.fstat(f.fileno())\n"
 171|              "                need(st.st_uid==os.geteuid() and st.st_nlink==1 and stat.S_ISREG(st.st_mode))\n"
 172|              "                need(path.resolve(strict=True)==path and 0<st.st_size<=limit)\n"
 173|              "                v=f.read(st.st_size+1)\n"
 174|              "                need(len(v)==st.st_size and os.path.samestat(st,path.lstat()) and os.fstat(f.fileno()).st_ctime_ns==st.st_ctime_ns)\n"
 175|              "                return v\n"
 176|              "        domain=BASE/RUN\n"
 177|              "        private(domain);private(domain/'projection')\n"
 178|              "        manifest=take(domain/'projection'/'committed',32<<20)\n"
 179|              "        ver,identity,history,closed,index=decode(manifest)\n"
 180|              "        need(ver=='HP07-projection-v1' and identity==sha(raw))\n"
 181|              "        need(set(index)=={'shared','20261006','20261007','20261008'})\n"
 182|              "        cpu=take(domain/'cpu.closed',8192)\n"
 183|              "        need(closed==sha(cpu) and history==fields[3]==decode(cpu)[0])\n"
 184|              "        put(BASE/(RUN+'.projection'),wire([RUN,identity,history,closed,sha(manifest)]))\n"
 185|              "        return True\n"
 186|              "    except Exception:\n"
 187|              "        return False\n"
 188|              "\n"
 189|              "def invoke(raw,site):\n")
 190|     s = edit(s, "        put(BASE/(RUN+'.'+name),wire([RUN,sha(raw),time.time_ns(),fields]))\n",
 191|              "        put(BASE/(RUN+'.'+name),wire([RUN,sha(raw),time.time_ns(),fields]))\n"
 192|              "        if name=='lease20261006':bind_projection(raw,fields)\n")
 193|     w[O] = s.encode()
 194|     EDITS.append(O)
 195| rows = []
 196| for row in z['pins.tsv'].decode().splitlines():
 197|     h, p = row.split('\t')
 198|     n = p.replace('\\', '/')
 199|     assert h == H(z[n])
 200|     rows.append(H(w[n]) + '\t' + p + '\n')
 201| w['pins.tsv'] = ''.join(rows).encode()
 202| mp[H(z['pins.tsv'])] = H(w['pins.tsv'])
 203| for k in w:
 204|     if k.endswith('.py'):
 205|         w[k] = remap(w[k], mp)
 206| spec.update(plan=H(plan), pins=H(w['pins.tsv']), projected=projected)
 207| for row in spec['modules'].values():
 208|     row['sha256'] = H(w[row['path']])
 209| for k, row in spec['files'].items():
 210|     n = 'pins.tsv' if k.endswith('pins.tsv') else k
 211|     row['review_only'] = H(w[n] if n in w else u[n])
 212| w['projection.json'] = dump(spec)
 213| if MODE == 'build':
 214|     w['server_call.py'] = edit(w['server_call.py'].decode(), H(z['projection.json']), H(w['projection.json'])).encode()
 215| 
 216| # closing checks, as make04 and as research 10's bind.py made them
 217| patch = []
 218| for scope, old, new in [('guest', v, u), ('outer', z, w)]:
 219|     for k, x in new.items():
 220|         if k.endswith('.py'):
 221|             ast.parse(x, feature_version=(3, 10))
 222|             if MODE == 'build':
 223|                 assert b'HP07-a04' not in x and b'pair1303_a04' not in x, k
 224|             for key, val in old.items():
 225|                 if val != new[key]:
 226|                     assert H(val).encode() not in x, (k, key)
 227|         if k != B and old.get(k) != x:
 228|             path = scope + '/' + k
 229|             patch.extend(difflib.unified_diff(old.get(k, b'').decode().splitlines(True), x.decode().splitlines(True), 'a/' + path, 'b/' + path))
 230| for row in w['pins.tsv'].decode().splitlines():
 231|     h, p = row.split('\t')
 232|     assert h == H(w[p.replace('\\', '/')]), p
 233| for d in spec['modules'].values():
 234|     assert H(w[d['path']]) == d['sha256']
 235| assert set(w) == set(z) and len(w) == 22
 236| assert set(u) == set(v) | ({V} if MODE == 'build' else set())
 237| assert json.loads(u['files.json']) == {k: H(x) for k, x in u.items() if k != 'files.json'}
 238| bound = pack(w)
 239| bindings = dict(projected, PLAN=H(plan), PINS=H(w['pins.tsv']), PROJECTION=H(w['projection.json']), BUNDLE24=H(bound),
 240|                 GRANT=spec['grant'], REVIEW=H(w['rhp21c.txt']), members={n: H(x) for n, x in w.items()})
 241| if MODE == 'selftest':
 242|     assert bound == b, 'selftest: archive differs from a04'
 243|     assert dump(bindings) == (A4 / 'bindings.json').read_bytes(), 'selftest: bindings differ from a04'
 244|     assert not patch
 245|     print('SELFTEST PASS: a04 archive and bindings reproduced byte for byte', H(bound))
 246| else:
 247|     changed_guest = sorted(k for k in u if v.get(k) != u[k])
 248|     changed_outer = sorted(k for k in w if z[k] != w[k])
 249|     print('guest members', len(u), 'changed', len(changed_guest))
 250|     print('outer members', len(w), 'changed', len(changed_outer))
 251|     print('edited', EDITS)
 252|     put('bound24_r2.zip', bound)
 253|     put('bindings.json', dump(bindings))
 254|     put('bound.diff', ''.join(patch).encode())
```

Its self-test (no rename, no edit) reproduced the a04 archive and its bindings byte for byte. Build output: guest members 55, changed 12; outer members 22, changed 16.

## 5. Synthetic evidence (real sandbox, real interpreter, real GPU; synthetic inputs, random weights, 2 windows per seed)

### synthetic driver trio.py used for runs 9896 and 9897 (HOLD is False for 9896, True for 9897)

```python
   1| """Isolated synthetic-only test. No import of a registration or dispatch entry point."""
   2| import os,sys,json,hashlib,socket,traceback
   3| from pathlib import Path
   4| from types import SimpleNamespace as NS
   5| root=Path(sys.argv[1])
   6| sys.path[:0]=[str(root),str(root/'combo05.zip')]
   7| import hp07_fd as fd
   8| raw=(root/'synthetic.json').read_bytes()
   9| r=json.loads(raw)
  10| fd.bind_synthetic(r)
  11| fd.attach(os.dup(0),r,hashlib.sha256(raw).hexdigest())
  12| os.close(0)
  13| os.open('/dev/null',os.O_RDONLY)
  14| import combo05 as c
  15| from cl131 import common as com, model_adapter as ma
  16| from cl1307_hp_heldout import sources,weights
  17| from cl1307_keyan10.hp import controller,ledger
  18| from cl1307_keyan10.hp.receipt import wire
  19| import time
  20| import numpy as np
  21| from types import MappingProxyType as F
  22| from cl1306_keyan10.auto.core.identity import DigestList
  23| from projection_vault import Quiet
  24| HOLD=@HOLD@
  25| assert c.GRANT==ledger.GRANT==r['grant'] and r['run']==sources.RUN=='SYNTHETIC_ONLY'
  26| assert not any(os.path.exists(row[2]) for row in r['objects'] if row[0]=='pair')
  27| for seed,row in zip(c.SEEDS,r['objects'][15:]):
  28|  assert row[1]=='weight_'+str(seed)
  29|  weights.PINS[seed]['checkpoint_sha256']=row[3]
  30| assert c.SEEDS==fd.SEEDS
  31| H=c.digest
  32| def checks(plans):
  33|  return [H(c.transport.encode(p[3])) for p in plans]
  34| def work(site,seed,remote):
  35|  try:
  36|   assert site.staging.state=='left' and site.staging.vfd is None and site.staging.stage is None
  37|   ws,a=site.pack.inputs
  38|   plans=c.preflight(seed,ws,a)
  39|   site.report_cpu_match_and_block(seed,c.ROSTER,checks(plans))
  40|   pin=ledger.pin(seed)
  41|   header=dict(run_id='SYNTHETIC_ONLY',global_step=0,epoch_completed=100,checkpoint_sha256=pin.checkpoint_sha256,
  42|               config_fingerprint=pin.config_fingerprint,autobot_sha256=ma.AUTOBOT_SHA256,matmul_precision='highest',deterministic=True)
  43|   ad=weights.load(site,NS(MA=ma,COM=com),pin,header)
  44|   assert site.attest_runtime(seed,ad)
  45|   print('strict synthetic weights.load / GPU before',seed,flush=True)
  46|   keys={w.key:p[1] for w,p in zip(ws,plans)}
  47|   dest=c.receipt.Restricted(site.fd,seed,c.GRANT,ws,keys)
  48|   red=c.reducer.Reducer(seed,c.ROSTER,dest)
  49|   sink=c.observe.Stream(red)
  50|   extra=c.policy.execute(c.m,ad,seed,ws,a,plans,sink,c.ACT.ridge)
  51|   expected=[156,3,156,extra]
  52|   assert sink.count==expected and ad.items==318+extra
  53|   red.finish(expected)
  54|   assert site.verify_frozen_runtime(seed,ad) and site.record_model_completion(seed,ad.identity,ad.calls,ad.items)
  55|   terminal=c.transport.send(remote,seed,c.ROSTER,c.GRANT,sink.paths)
  56|   site.seal_child_summary(seed,terminal,expected,red)
  57|   print('verified paired counts',seed,expected,'forward calls',ad.calls,'items',ad.items,flush=True)
  58|  except BaseException:
  59|   traceback.print_exc()
  60|   raise
  61| def stage_pack(seed):
  62|  # same recipe as research 10's policy_restore.py: one common synthetic cache across seeds
  63|  ws,a=c.make_inputs(c.SEEDS[0])
  64|  for row,win in zip(c.ROSTER,ws):
  65|   assert row[0]==win.key
  66|   win.system=seed;win.rec=row[1];win.day=row[2]
  67|   win.single=F({k:np.frombuffer(v.tobytes(),v.dtype).reshape(v.shape) for k,v in win.single.items()})
  68|   win.kind=win.single['a_type']
  69|   for k in ('tensor_sha256','post_ids_sha256'):win.side[k]=DigestList(win.side[k],len(win.kind))
  70|   win.side=F(win.side);win.hist=F(win.hist)
  71|  plans=c.preflight(seed,ws,a)
  72|  pchecks=F({win.key:H(c.transport.encode(p[3])) for win,p in zip(ws,plans)})
  73|  pin=ledger.pin(seed)
  74|  return NS(windows=ws,pin=pin,header=F({'mock':seed}),grant=pin.grant,authorised_roster=c.ROSTER,
  75|   coefficients=F(a),f0_columns=tuple(range(36)),bound_f0_columns=tuple(range(36)),
  76|   companions=F({r.key:tuple(sorted(p[1])) for r,p in zip(ws,plans)})),pchecks
  77| def main():
  78|  site=controller.Site(r,root,{k:H((root/k).read_bytes()) for k in ['trio.py','combo05.zip','hp07_fd.py']})
  79|  site.fd=os.open(fd.BASE,os.O_RDONLY|os.O_DIRECTORY)
  80|  site.domain=fd.BASE
  81|  site.gpu={'minimum':27<<30}
  82|  assert site.staging is None
  83|  site.staging=Quiet(site.fd,hashlib.sha256(raw).hexdigest())
  84|  assert site.staging.state=='open' and os.path.isdir(fd.BASE+'/projection')
  85|  site.counter=ledger.Counter(site.fd)
  86|  io1=sources.Once(site,com,'H')
  87|  for phase,item,path,sha,n in r['objects'][:15]:
  88|   assert io1.read(item,path,sha)==('SYNTHETIC-ONLY-'+item[9:]).encode()
  89|  data={};expected={};paths={}
  90|  try:
  91|   for seed in c.SEEDS:
  92|    ws,a=c.make_inputs(seed)
  93|    expected[seed]=checks(c.preflight(seed,ws,a))
  94|    pack,pchecks=stage_pack(seed)
  95|    if seed==c.SEEDS[0]:site.staging.shared((b'synthetic',tuple(c.ROSTER),tuple(r+('sim',) for r in c.ROSTER)),pack.windows)
  96|    if HOLD and seed==c.SEEDS[1]:pack.header=F({'mock':object()})
  97|    site.staging.seed(seed,pack,pchecks)
  98|    print('projection step',seed,site.staging.state,flush=True)
  99|    data[seed],remote=socket.socketpair()
 100|    site.register_pair(seed,data[seed],remote)
 101|    with remote:site.start_projected_cpu(work,seed,remote,NS(authorised_roster=c.ROSTER,inputs=(ws,a)))
 102|   for seed,task in site.tasks.items():
 103|    assert task.preflight_result().h_trajectory_digests==expected[seed] and site.cpu_only_since_start(task.ref)
 104|   assert site.confirm_all_three_historical_checks() and site.device_clear()
 105|   assert site.staging.state==('held' if HOLD else 'sealed') and bool(site.staging.receipt)==(not HOLD) and site.staging.vfd is None
 106|   print('projection after CPU close',site.staging.state,flush=True)
 107|   site.ready=True
 108|   print('synthetic three forked CPU checks closed before GPU',flush=True)
 109|   for seed,task in site.tasks.items():
 110|    task.authorize_device_once()
 111|    with data[seed] as link:received,digest=c.transport.receive(link,seed,c.ROSTER,c.GRANT,dict(zip([w for w,_,_ in c.ROSTER],expected[seed])))
 112|    assert task.reconcile_terminal(digest,0)
 113|    paths.update(received)
 114|   assert site.original_exits_and_eof_bound(c.SEEDS) and site.counters_reconciled()
 115|   reports=c.observe.aggregate(paths,c.ROSTER,list(c.ROSTER))
 116|   assert len(reports)==6 and site.commit_restricted_summary_only(reports)
 117|   print('transport, reducer, terminal, aggregate PASS',len(paths),len(reports),[i['exit'] for i in site.completed.values()],flush=True)
 118|   site.first_ns=time.time_ns()
 119|   assert site.durable_pending_pc() and site.close_projection_lifetime(sources.RUN)
 120|   print('durable pending record and lifetime close PASS',flush=True)
 121|   if not HOLD:
 122|    from projection_vault import Restore,Codec
 123|    ident=hashlib.sha256(raw).hexdigest();closed=hashlib.sha256((Path(fd.BASE)/'cpu.closed').read_bytes()).hexdigest()
 124|    used=[]
 125|    def claim(*x):
 126|     assert x==(site.staging.receipt,ident,site.history,closed) and not used
 127|     used.append(1);return True
 128|    vfd=os.open(fd.BASE+'/projection',os.O_RDONLY|os.O_DIRECTORY)
 129|    st=Restore(vfd,Codec(DigestList),site.staging.receipt,ident,site.history,closed,claim)
 130|    st.shared(lambda x,y,z:[q[:3] for q in z])
 131|    for seed in c.SEEDS:
 132|     p,q=st.seed(seed,ledger.pin(seed),c.transport.encode)
 133|     plans=c.preflight(seed,p.windows,p.coefficients)
 134|     assert all(hashlib.sha256(c.transport.encode(v[3])).hexdigest()==q[w.key] for w,v in zip(p.windows,plans))
 135|     print('restore read-back',seed,'strict preflight on restored projection PASS',len(plans),sum(len(w.kind) for w in p.windows),flush=True)
 136|    os.close(vfd)
 137|  finally:
 138|   site.stop()
 139|   fd.control.close()
 140| main()
```

Run 9896 (save succeeds):

```text
SYNTH only: idle, markers clear, no competing compute
kept folder /home/USERX/HP_SYNTH_ONLY_pj0h5cds
synthetic random CPU fixture x3
synthetic bound
projection step 20261006 open
projection step 20261007 open
projection step 20261008 open
projection after CPU close sealed
synthetic three forked CPU checks closed before GPU
synthetic lease20261006
host projection record True
synthetic claim20261006
synthetic gpu20261006_0
strict synthetic weights.load / GPU before 20261006
synthetic gpu20261006_1
verified paired counts 20261006 [156, 3, 156, 0] forward calls 163 items 318
synthetic lease20261007
synthetic claim20261007
synthetic gpu20261007_0
strict synthetic weights.load / GPU before 20261007
synthetic gpu20261007_1
verified paired counts 20261007 [156, 3, 156, 0] forward calls 163 items 318
synthetic lease20261008
synthetic claim20261008
synthetic gpu20261008_0
strict synthetic weights.load / GPU before 20261008
synthetic gpu20261008_1
verified paired counts 20261008 [156, 3, 156, 0] forward calls 163 items 318
transport, reducer, terminal, aggregate PASS 6 6 [0, 0, 0]
durable pending record and lifetime close PASS
restore read-back 20261006 strict preflight on restored projection PASS 2 156
restore read-back 20261007 strict preflight on restored projection PASS 2 156
restore read-back 20261008 strict preflight on restored projection PASS 2 156
guest 0 idle_after True
SYNTHETIC_ONLY supervisor verified 3 leases,3 claims,6 PID attestations
output [('20261006.env', 2175), ('20261006.events', 456), ('20261006.idx', 7632), ('20261006.summary', 12903), ('20261007.env', 2175), ('20261007.events', 456), ('20261007.idx', 7632), ('20261007.summary', 13207), ('20261008.env', 2175), ('20261008.events', 456), ('20261008.idx', 7632), ('20261008.summary', 12923), ('H.events', 3703), ('admin.closed', 2395), ('child1.wait', 33), ('child2.wait', 33), ('child3.wait', 33), ('closed.json', 8814), ('cpu.closed', 1948), ('pending.pc', 253), ('projection', 4096)]
projection [('20261006', 1204419), ('20261007', 1204419), ('20261008', 1204419), ('committed', 1447), ('shared', 520174)]
host record ["output","73e97463f5c1bace9f057d1736f88539cb7236be076d6f33dd05d3e5eefe2389","970879b0e8832c902351c09dd80b5d6545991d11eebc3523d80d3ba3ab359c1a","d637bf641cc6be920d3dd94c36af95ba14a131d13fed400216c9cb0
PROJECTION committed and bound by the host routine
```

Run 9897 (second seed save made to fail):

```text
SYNTH only: idle, markers clear, no competing compute
kept folder /home/USERX/HP_SYNTH_ONLY_b12papaa
synthetic random CPU fixture x3
synthetic bound
projection step 20261006 open
projection step 20261007 held
projection step 20261008 held
projection after CPU close held
synthetic three forked CPU checks closed before GPU
synthetic lease20261006
host projection record False
synthetic claim20261006
synthetic gpu20261006_0
strict synthetic weights.load / GPU before 20261006
synthetic gpu20261006_1
verified paired counts 20261006 [156, 3, 156, 0] forward calls 163 items 318
synthetic lease20261007
synthetic claim20261007
synthetic gpu20261007_0
strict synthetic weights.load / GPU before 20261007
synthetic gpu20261007_1
verified paired counts 20261007 [156, 3, 156, 0] forward calls 163 items 318
synthetic lease20261008
synthetic claim20261008
synthetic gpu20261008_0
strict synthetic weights.load / GPU before 20261008
synthetic gpu20261008_1
verified paired counts 20261008 [156, 3, 156, 0] forward calls 163 items 318
transport, reducer, terminal, aggregate PASS 6 6 [0, 0, 0]
durable pending record and lifetime close PASS
guest 0 idle_after True
SYNTHETIC_ONLY supervisor verified 3 leases,3 claims,6 PID attestations
output [('20261006.env', 2175), ('20261006.events', 456), ('20261006.idx', 7632), ('20261006.summary', 12903), ('20261007.env', 2175), ('20261007.events', 456), ('20261007.idx', 7632), ('20261007.summary', 13207), ('20261008.env', 2175), ('20261008.events', 456), ('20261008.idx', 7632), ('20261008.summary', 12923), ('H.events', 3703), ('admin.closed', 2394), ('child1.wait', 33), ('child2.wait', 33), ('child3.wait', 33), ('closed.json', 8813), ('cpu.closed', 1947), ('pending.pc', 253), ('projection', 4096), ('projection.held', 43)]
projection [('20261006', 1204419), ('20261007', 0), ('shared', 520174)]
held marker ["HP07-projection-v1","seed2","ValueError"]
PROJECTION held with marker, run unaffected
```

Run 9898 (the earlier author's administrative simulation of the order path on the a05 files, in a sandbox without /home):

```text
2026-12-19T15:31:29+08:00
sandbox without /home, python 3.10.22 files 30
SIMULATED participant/receiver/scheduler order exact, altered rejected; no registry or source access
BUDGET {'memory_min': 115635145752, 'gpu_min': 27917287425, 'disk_min': 2147483648, 'memory_spare': 328971240, 'gpu_spare': 1073741823, 'disk_spare': 2147483648, 'process_spare': {'6': 4294967296, '7': 4294967296, '8': 4294967296}} phases 15 min 562025835
PASS pre-P numeric and administrative interfaces only
simulation rc 0
2026-12-19T15:31:29+08:00
```

Run 9899 (read-only precheck = the same `fresh()` checks as parent29.py, on the real host):

```text
2026-12-19T15:32:38+08:00
MTR markers {'CLOSED.json': True, 'TRAINING_HOLD': False, 'GPU0.priority.json': False, 'downstream': False, '20261006_predict': False, '20261007_predict': False, '20261008_predict': False, '20261006_pair': False, '20261007_pair': False, '20261008_pair': False}
compute count 0
CPU 24 (511831, 511831) (8388608, -1)
pid room 337773
binary libscipy_openblas64_-56d6093b.so 0bd815d04b6b54990e3cccc7528fbb696456d09569f533d0390c13f0cdc4dd4a
binary _multiarray_umath.cpython-310-x86_64-linux-gnu.so c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5
mem 126159605760 120259084288
{'ts': 1797665559018498231, 'k6': 0, 'mem': 126159605760, 'gpu': 'GPU-ID-X', 'free': 32135, 'driver': '610.57.04'}
disk 1268724334592 inodes 232109900
2026-12-19T15:32:39+08:00
```

## 6. What the synthetic runs do NOT execute (declared gaps)

- `controller.consumed_scope` (where `Quiet` is created in the real run, using `sys.argv[2]` and `statv`), `parent_r2.Run.__init__` and `Run.start_cpu_only` (the two save calls with real objects), the `dispatch` loops and `entry.py` run only on real inputs. In the synthetic driver the holder is created by hand and the save calls are made by the driver.
- Real object sizes: about 4,800 windows per seed, frames of a few MB each, about 73 GB in total, on an ext4 hard disk volume with about 1.27 TB free. Time for the save is estimated at 30 to 45 minutes, not measured.
- The memory budget of the run is unchanged from a04 (the host must show about 112 GiB available at admission; total RAM about 125 GiB). The save adds page cache and dirty pages.

## 7. Questions

1. Fail-open: is there any path by which the projection save (creation in `consumed_scope`, `Quiet.shared/seed/confirm/leave/drop`, the edits in `parent_r2.py`, `workers.py`, `confirm_all_three_historical_checks`, `finally`) can raise into, hang, or change the behaviour or the recorded bytes of the existing flow? Consider exceptions raised while evaluating arguments, `BaseException` subclasses, `MemoryError`, the forked child's copy of the holder and its descriptor, `os.fsync` on a slow disk, the page cache and dirty pages from writing about 73 GB shortly before three children and GPU work start under a tight memory budget, and `Stage.write` reading every file back.
2. `cpu.closed`: in a04 the record was written by `put(self.fd,'cpu.closed',wire([...]))`. In a05 the bytes are built first, the seal runs, then `put` writes them. Can the seal change what is written or prevent it?
3. Host routine `bind_projection` inside `event()`: can it raise, block the handshake for long, or write something that a later step of the shown code would trip over? Is its check of the committed manifest against `cpu.closed` sound?
4. Variable A: any reason `TORCHINDUCTOR_CACHE_DIR` could alter numeric results or fail in a `--clearenv` sandbox with a private tmpfs /tmp? Any other lookup of the user name that torch 2.11 / numpy 2.2 would make later (weights load, CUDA init, cuDNN, `torch.load`) and that the synthetic run 9896 would not have reached?
5. `previous05.inc`: given the a04 state shown, would any line wrongly refuse (or wrongly accept)?
6. `make05.py`: any way the digest carry could leave an inconsistent pin that its closing checks would not catch?
7. Anything else that could stop a05 after the restricted read.
