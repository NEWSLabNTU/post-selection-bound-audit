"""Build the isolated candidate from verified code only. No operational imports."""
import ast, difflib, hashlib, io, json, zipfile
from pathlib import Path
here = Path(__file__).resolve().parent
r = here.parent/'cl1307_hp_fd_r2'
def sha(b): return hashlib.sha256(b).hexdigest()
def check(ok):
    if not ok: raise ValueError('unexpected source')
def save(k,b):
    path = here/k
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists(): check(path.read_bytes()==b)
    else:
        with path.open('xb') as f: f.write(b)
def diff(k,b,c):
    save('diff/'+k+'.diff',''.join(difflib.unified_diff(
        b.decode().splitlines(True),c.decode().splitlines(True),'r2/'+k,'candidate/'+k)).encode())
def change(src,old,new):
    check(src.count(old)==1)
    return src.replace(old,new)
def build():
    archive=(r/'code_only.zip').read_bytes()
    check(sha(archive)=='47280697e39af7d2a7dbd430b5ee4c554fd0b7511fddc6576eca5d17bd5e8da4')
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        before={n:z.read(n) for n in z.namelist()}
    data=before.copy()
    manifest=data.pop('files.json')
    check(sha(manifest)=='8a7fa1274abef0406fffbcb0432f4df2cbb97202b5f3b13f5e78b3da43c8b341')
    check(json.loads(manifest)=={n:sha(b) for n,b in data.items()})
    src='cl1307_hp_heldout/sources.py'
    ctl='cl1307_keyan10/hp/controller.py'
    s=change(data[src].decode(),'import stat\n','import stat\nimport time\n')
    line='                fd = hold(parts[-1], parent, os.O_NONBLOCK)'
    s=change(s,line,line+'''
                if item == 'attributes':
                    opened = time.time_ns()
                    self.site.first_descriptor(opened, ticket)''')
    data[src]=s.encode()
    c=change(data[ctl].decode(),'    def durable_pending_pc(self):','''    def first_descriptor(self,opened,ticket):
        need(ticket.book is self.counter and self.counter.seq==1 and not hasattr(self,'first_ns'))
        self.first_ns=opened
        put(self.fd,'first.fd',wire([RUN,GRANT,self.parent_pid,opened,self.counter.chain.hex()]))
    def durable_pending_pc(self):
        # Only the administrative projection. The private summary is never reopened.
        children={s:{k:self.completed[s][k] for k in ('process','exit','raw_wait','weight')}
                  for s in SEEDS}
        put(self.fd,'admin.closed',wire([RUN,GRANT,self.first_ns,self.history,self.proof,children]))''')
    data[ctl]=c.encode()
    for name in (src,ctl):
        ast.parse(data[name],feature_version=(3,10))
        save('changes/'+name,data[name])
        diff(name,before[name],data[name])
    files={k:sha(v) for k,v in sorted(data.items())}
    tree=sha((json.dumps(sorted(files.items()),separators=(',',':'))+'\n').encode())
    data['files.json']=(json.dumps(files,indent=1,sort_keys=True)+'\n').encode()
    save('files.json',data['files.json'])
    diff('files.json',manifest,data['files.json'])
    blob=io.BytesIO()
    with zipfile.ZipFile(blob,'w') as z:
        for k,v in sorted(data.items()):
            info=zipfile.ZipInfo(k)
            info.create_system=3
            info.external_attr=0o100400<<16
            z.writestr(info,v)
    save('code_only.zip',blob.getvalue())
    outer=(r/'origin_outer.py').read_bytes()
    check(sha(outer)=='417213896714f186f2e28a0bdcb1cc697b0ebe4096a9b4b34cd4ed686080c77c')
    text=outer.decode()
    binds=dict(MANIFEST=sha(data['files.json']),TREE=tree,BUNDLE=sha(blob.getvalue()))
    for key,value in binds.items():
        old,=[line for line in text.splitlines() if line.startswith(key+'=')]
        text=change(text,old,key+'='+repr(value))
    save('origin_outer.py',text.encode())
    diff('origin_outer.py',outer,text.encode())
    print('Guest changes:',[n for n in files if before[n]!=data[n]])
    for key,value in binds.items(): print(key,value)
    print('OUTER',sha(text.encode()))
if __name__=='__main__': build()
