from pathlib import Path
import json,hashlib,difflib
a=Path(__file__).resolve().parents[1]/'join30'
d=a/'outer30_r2'
sha=lambda b:hashlib.sha256(b).hexdigest()
wire=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def read(n,pin):
 b=(a/n).read_bytes()
 assert sha(b)==pin
 return b
m=json.loads(read('FILES.json','c1a7f7cf6b420a92119493af257aa0a949d09959864068a48f62873d5f859fd5'))
o=json.loads(read('outer30.json','e67dd71ff2b5241a181e86cbb2234375c3e5b22f57a7bc212a51421dc0552401'))
assert all(sha((a/'tree'/n).read_bytes())==h for n,h in m.items())
diff=[]
def put(p,b):
 with p.open('xb') as f:f.write(b)
 assert p.read_bytes()==b
 return sha(b)
def edit(n,edits):
 before=read('outer30/'+n,o[n]).decode() if n in o else ''
 s=before
 for x,y in edits:
  assert s.count(x)==1,x
  s=s.replace(x,y)
 if s!=before:diff.extend(difflib.unified_diff(before.splitlines(True),s.splitlines(True),'outer30/'+n,'outer30_r2/'+n))
 compile(s,n,'exec')
 o[n]=put(d/n,s.encode())
d.mkdir()
policy='DenseTNT-T1-internal-primary8-supplement33'
edit('summary30.py',[('',Path(__file__).with_name('summary30.py').read_text(encoding='utf8'))])
edit('admin24.py',[("return dict(status='closed',exit=rc,returned=ret,detach=detach)", """from summary30 import project
        # Only a verified zero-exit 241 parent can release the approved aggregate schema.
        paper=project(root,u,read(root/'go'),ret)
        return dict(status='closed',exit=rc,returned=ret,detach=detach,paper=paper)""")])
for n in ('worker24.py','leg24.py','dependencies24.py'):edit(n,[])
pre="""def prestage():
    need(type(u['issue_by']) is type(u['terminal_by']) is int)
    need(all(type(u[k]) is int for k in ('peak_bytes','reserve_bytes','remaining_quota','disk_needed','inode_needed','not_before_ns','expires_ns','site_until_ns')))
    need(u['cpus']==sorted(set(u['cpus'])) and all(type(v) is int and v>=0 for v in u['cpus']))
    need(set(u['pairs'])==set(map(str,(20261006,20261007,20261008))))
    need(all(re.fullmatch('[a-f0-9]{64}',v) for v in u['pairs'].values()))
    need(not os.path.lexists(WORK))
    loc=N.parent.parent/'records'
    need(loc.is_dir() and (L.parent/'ssh_log').is_dir())
    for op in ('stage','start','bind','arm','connected','transfer'):
        need(not os.path.lexists(loc/('cl1330_t1_'+op)))
    from tree import relay19 as relay
    need(Path(relay.__file__).resolve()==C/'relay19.py' and Path(relay.relay.__file__).resolve()==C/'relay.py')
    check(C/'relay.py',relay.RELAY)
    need(transport.SYSTEM_SSH==wf.SSH==relay.EXE)
    check(relay.EXE,relay.SSH)
    need(transport.HERE==TR and transport.T5==T)
    need((N.parent.parents[2]/'cl820_labdrive_loader/exec')==TR)
    # Validate both envelopes before any local stage record or invocation.
    for host in HOSTS:
        body=stage(host,code[host]).decode()
        need(not ssh_log.DENY.search(body) and not ssh_log.RM.findall(body))

"""
edit('pc24.py',[("X=K.parent/", "X=K.parents[1]/"),
 ("PC sees public metadata and transports ciphertext only via relay19.","PC relays ciphertext only via relay19. Approved 241 aggregate projection at verified exit only."),
 ("D.name=='outer30'", "D.name=='outer30_r2'"),
 ("    need(u['tree']==MANIFEST", "    need(u['paper_scope']=="+repr(policy)+")\n    need(u['tree']==MANIFEST"),
 ("(*CORE,'pc24.py')","(*CORE,'pc24.py','summary30.py')"),
 ("        for n,h in pins.items():","        if host=='241':tree['summary30.py']=(D/'summary30.py').read_bytes()\n        for n,h in pins.items():"),
 ("def stage(host,code):",pre+"def stage(host,code):"),
 ("        WORK.mkdir()", "        prestage()\n        WORK.mkdir()"),
 ("        print(wire(result).decode())","        print('exit241 receipt',ident(result))")])
print('bundle',put(a/'outer30_r2.json',wire(o)))
for host in ('118','241'):
 old=json.loads((a/('outer30_'+host+'.json')).read_bytes())
 cur={n:(o if n in o else m)[n] for n in old}
 if host=='241':cur['summary30.py']=o['summary30.py']
 print(host,len(cur),[n for n in cur if cur[n]!=old.get(n)],put(a/('outer30_r2_'+host+'.json'),wire(cur)))
print('diff',put(a/'outer30_r2.diff',''.join(diff).encode()))
