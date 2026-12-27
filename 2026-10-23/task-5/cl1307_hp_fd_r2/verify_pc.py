"""Static cross-checks only. Never import the candidate or run a fixture."""
from pathlib import Path
import ast,csv,hashlib,json,zipfile
d=Path(__file__).resolve().parent
root=d.parent
a=root/'cl1307_keyan10'
def need(b):
    if not b:raise ValueError('HOLD')
def hashof(b):return hashlib.sha256(b).hexdigest()
def parse(raw):return ast.parse(raw,feature_version=(3,10))
def function(node,name):
    for part in name.split('.'):
        node=next(v for v in node.body if isinstance(v,(ast.FunctionDef,ast.ClassDef)) and v.name==part)
    return node
def constant(node,key):
    v=next(x.value for x in node.body if isinstance(x,ast.Assign) and ast.unparse(x.targets[0])==key)
    if isinstance(v,ast.Tuple):
        return tuple(constant(node,x.id) if isinstance(x,ast.Name) else ast.literal_eval(x) for x in v.elts)
    return ast.literal_eval(v)
def calls(node,k):return [x for x in ast.walk(node) if isinstance(x,ast.Call) and ast.unparse(x.func)==k]
def order(node,key,*names):
    n=function(node,key)
    lines=[min(c.lineno for c in calls(n,name)) for name in names]
    need(lines==sorted(set(lines)))
    print(key,*lines)
with zipfile.ZipFile(d/'code_only.zip') as z:
    files=json.loads(z.read('files.json'))
    need(len(files)==51 and len(z.namelist())==52 and all(hashof(z.read(k))==v for k,v in files.items()))
    need(z.read('files.json')==(d/'files.json').read_bytes())
    old=json.loads((a/'hp/files.json').read_bytes())
    change={k for k,v in files.items() if old.get(k)!=v}
    need(change=={'hp07_fd.py','entry.py','cl1307_hp_heldout/sources.py','cl1307_keyan10/hp/workers.py','cl1307_keyan10/hp/controller.py'})
    need(set(old)<=set(files))
    with (d/'CODE.tsv').open(encoding='utf8') as f:
        entries=list(csv.DictReader(f,delimiter='\t'))
    need(len(entries)==51 and all(z.read(r['member'])==(root/r['local'].replace('\\','/')).read_bytes() for r in entries))
    modules={Path(k).stem:parse(z.read(k)) for k in files if k.endswith('.py')}
outer=parse((d/'origin_outer.py').read_bytes())
link=modules['hp07_fd']
need(constant(outer,'LINK')==files['hp07_fd.py'])
need(constant(outer,'MANIFEST')==hashof((d/'files.json').read_bytes()))
need(constant(outer,'BUNDLE')==hashof((d/'code_only.zip').read_bytes()))
need(constant(outer,'OBJECTS')==constant(link,'OBJECTS'))
need(constant(outer,'REVIEWS')==[hashof((a/'work'/x).read_bytes()) for x in ('revhp.txt','revhp2.txt','revhp3.txt')])
need(constant(modules['controller'],'GPU')==constant(link,'GPU'))
before=root/'cl1307_hp_fd'
prior=json.loads((before/'files.json').read_bytes())
need(set(prior)==set(files) and [k for k in prior if prior[k]!=files[k]]==['hp07_fd.py'])
old=parse((before/'patches/hp07_fd.py').read_bytes())
for n in old.body:
    if isinstance(n,ast.FunctionDef) and n.name not in ('mounts','supervise'):
        need(ast.dump(n)==ast.dump(function(link,n.name)))
expected={'/dev/null':(1,3),'/dev/zero':(1,5),'/dev/full':(1,7),
          '/dev/random':(1,8),'/dev/urandom':(1,9),'/dev/tty':(5,0)}
need(constant(link,'STANDARD')==expected)
m=function(link,'mounts')
guard=[x for x in ast.walk(m) if isinstance(x,ast.If) and ast.unparse(x.test)=='path in STANDARD']
need(len(guard)==1 and len(calls(guard[0],'os.lstat'))==1)
need('stat.S_ISCHR(st.st_mode) and (os.major(st.st_rdev), os.minor(st.st_rdev)) == STANDARD[path]' in ast.unparse(guard[0]))
need('nodes.append((path, st.st_dev, st.st_ino, st.st_rdev))' in ast.unparse(guard[0]))
need('wire(nodes)' in ast.unparse(m) and "path.startswith(('/proc/', '/sys/', '/usr/'))" in ast.unparse(m))
need(len(calls(link,'mounts'))==2 and "need(mounts(r, raw) == view)" in ast.unparse(function(link,'supervise')))
need("record('bound', [parent, local, birth, h(raw).hex()])" in ast.unparse(link))
need('wire([RUN, sha(raw), time.time_ns(), fields])' in ast.unparse(outer))
need("status='PENDING_PC' if proof else 'LOCK', proof=proof" in ast.unparse(outer))
pc=parse((d/'pc_reconcile.py').read_bytes())
receipt=ast.unparse(function(pc,'disposition'))
for part in ("outer.status == 'PENDING_PC'",'run, admission, stamp, identity = outer.bound',
             'host, local, birth, mount = identity','host == outer.pid and local == heldout.pid and host != outer.wrapper',
             'digest(admission) == digest(pre.admission_sha256)','proof = digest(outer.proof)',
             'proof == digest(heldout.pending_sha) == digest(original_readback.pending_sha)',
             'original_readback.durable is True',constant(outer,'MANIFEST')):
    if part!=constant(outer,'MANIFEST'):part=ast.unparse(ast.parse(part))
    need(part in receipt and receipt.index(part)<receipt.index('result.update('))
guard_digest="type(x) is str and re.fullmatch('[0-9a-f]{64}', x) and int(x, 16) > 0"
need(ast.unparse(ast.parse(guard_digest)) in ast.unparse(function(pc,'digest')))
need("'state': 'LOCK'" in receipt and "'retry': False" in receipt)
print('PASS static device checks, bound event order, host/local mapping, three digest guards, PENDING_PC and lock default.')
for n,src in [(9503,'admin241.sh'),(9504,'features241.sh')]:
    p=root/'cl131_post_seed2_tools/phase_b/ssh_log'/('%s_10.4.42.241'%n)
    meta=json.loads((p/'meta.json').read_bytes())
    need(meta['rc']==0 and meta['request_sha256']==hashof((root/'cl1307_hp_site'/src).read_bytes()))
    out=(p/'stdout.txt').read_bytes()
    need(hashof(out)==meta['stdout_sha256'])
    if n==9503:
        for k in ('PYHASH','BWRAP','SMI'):need(constant(link,k).encode() in out)
    else:
        for option in ('--perms','--chmod','--unshare-pid','--ro-bind','--tmpfs'):need(option.encode() in out)
order(outer,'invoke','live','put','bridge.sandbox','subprocess.Popen','bridge.supervise','proc.wait')
order(modules['entry'],'main','read','hp07_fd.attach','execute')
order(modules['dispatch'],'dispatch','interface.barrier','run.confirm_all_three_historical_checks',
      'run.confirm_mtr06_released_and_lease_241_gpu0','proc.authorize_device_once','transport.receive','proc.reconcile_terminal')
order(modules['workers'],'Task.authorize_device_once','s.device_clear','hp07_fd.release','self.ctl.shutdown')
order(modules['workers'],'Workers.report_cpu_match_and_block','self.ctl.sendall','hp07_fd.accept','Counter')
order(modules['sources'],'Once.read','self.site.member','ticket.authorized_before_open','hp07_fd.claim','ticket.accept_descriptor','f.read','ticket.verified','ticket.closed_and_recorded')
order(link,'release','s.historical_receipts_same_grant','s.current_identity','control.send','take_fd','send_fd')
order(link,'claim','ticket.authorized_before_open','site.device_link.send','take_fd','fcntl.fcntl','os.lseek')
order(link,'supervise','mounts','host.send','gpu','channel','send_fd','deliver')
order(link,'deliver','os.fstat','send_fd')
need(len(calls(link,'deliver'))==1 and len(calls(link,'os.open'))==1)
need(not any(calls(link,'socket.'+x) for x in ('bind','listen','connect')))
need(len(calls(outer,'subprocess.Popen'))==1)
for x in ['controller','workers','sources','entry']:
    for c in ast.walk(modules[x]):
        if isinstance(c,ast.Call) and ast.unparse(c.func).startswith('hp07_fd.'):
            name=c.func.attr
            need(len(c.args)==len(function(link,name).args.args))
need(len(calls(function(link,'sandbox'),'history'))==1)
need("x[0] == 'H'" in ast.unparse(function(link,'history')))
need(not any('ckpt' in x or 'formal_s' in x for x in constant(link,'RUNTIME')))
need(len(list((d/'diff').rglob('*.diff')))==5)
print('PASS byte bindings, review references, two administrative receipts, AST call order and bridge arities.')
print('Static only. No execution of outer, guest, sockets, mount, admission, GPU or object path.')
