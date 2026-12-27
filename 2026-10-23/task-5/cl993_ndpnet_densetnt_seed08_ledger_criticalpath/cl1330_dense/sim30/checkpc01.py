"""Windows PC local checks only. Deny network, subprocesses, credential paths and live calls."""
import os,sys,hashlib,json,time,ast,shutil,importlib.util
from pathlib import Path
a=Path(__file__).resolve().parents[1]/'join30';d=a/'outer30_r2'
t5=Path.cwd().resolve()
assert sys.dont_write_bytecode and sys.flags.isolated and __debug__
def guard(event,args):
 if event in ('socket.connect','socket.bind','socket.getaddrinfo','os.system','subprocess.Popen','os.mkdir','os.rename','os.remove'):raise AssertionError(event)
 if event=='open' and ('.ssh' in str(args[0]) or isinstance(args[1],str) and any(c in args[1] for c in 'wax+')):raise AssertionError('no access')
sys.addaudithook(guard)
sys.path.insert(0,str(d))
import pc24 as pc
assert pc.D==d and pc.T==t5 and pc.C==a/'tree' and pc.K==a
assert pc.X==t5/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1324_dense'
assert pc.N==pc.X.parent/'n0_entry/tools/n0_118.py'
assert pc.WORK==a/'event30'
assert str(a).isascii() and not pc.WORK.exists()
real=pc.check
pins={}
ev={n:('SYNTHETIC unissued '+n).encode() for n in 'owner request review accepted_K6 T1_private unspent_proof site_proof provenance'.split()}
def check(p,h):
 if p.parent==a/'evidence30':
  assert pc.sha(ev[p.name])==h
  return ev[p.name]
 v=real(p,h)
 if a not in p.parents:
  assert p.is_file() and p.resolve()==p
  pins[str(p)]=h
 return v
pc.check=check
m=json.loads(real(a/'FILES.json',pc.MANIFEST))
bundle=json.loads(real(a/'outer30_r2.json','eda33294a258ab7732027bd357c36e9c4294b4bc3a2b075e343be03eee7391ec'))
now=int(time.time())
u=pc.u=dict({k:pc.sha(v) for k,v in ev.items()},ruling=pc.sha(ev['owner']),exclusive=True,unspent=dict.fromkeys(pc.HOSTS,True),prior='unspent',
 K6_decision='accepted',K6_groups=107,scope='T1',private_scope='T1',model='DenseTNT',attempt='DenseTNT-CL1330-T1-offline-fixture',
 tree=pc.MANIFEST,threads=1,rss_gib=32,pairs={str(s):pc.ident(['mock',s]) for s in range(20261006,20261009)},
 B5='0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073',bundle=pc.ident(bundle),
 activation='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb',paper_scope='DenseTNT-T1-internal-primary8-supplement33',
 links=m['LINKS.tsv'],layout=m['LAYOUT.tsv'],registrar=m['registrar24.py'],provider_code=m['provider24.py'],
 reader_sha=next(h for n,h in m.items() if n.endswith('/reader_r2.py')),refs=next(h for n,h in m.items() if n.endswith('/train_refs.json')),
 not_before_ns=now*10**9,issue_by=now+100,handoff_by=now+200,expires_ns=(now+300)*10**9,site_until_ns=(now+305)*10**9,terminal_by=now+310,seconds=205,
 peak_bytes=70*2**30,reserve_bytes=24*2**30,cpus=list(range(24)),disk_needed=1024,remaining_quota=2048,inode_needed=1)
pc.code=pc.verify()
sys.path[:0]=list(map(str,(pc.C.parent,pc.W,pc.TR,pc.L.parent)))
import pipes_pc as wf,transport,ssh_log
for module,folder in ((wf,pc.W),(transport,pc.TR),(ssh_log,pc.L.parent)):
 assert Path(module.__file__).resolve()==folder/(module.__name__+'.py')
pc.wf,pc.transport,pc.ssh_log=wf,transport,ssh_log
assert shutil.which('ssh') and Path(shutil.which('ssh')).resolve()==wf.SSH
assert transport.SSH_TARGETS['118'][1]==t5/'cl776_server118_survey/exec/records/known_hosts_118_ed25519'
check(transport.SSH_TARGETS['118'][1],transport.SSH_TARGETS['118'][2])
assert type(u['seconds']) is type(u['handoff_by']) is int
assert u['not_before_ns']<=time.time_ns()<u['issue_by']*10**9<u['handoff_by']*10**9<u['expires_ns']
assert u['expires_ns']<=u['site_until_ns'] and u['expires_ns']<u['terminal_by']*10**9
assert u['peak_bytes']>=32*2**30 and u['reserve_bytes']>=0 and u['cpus']
assert u['remaining_quota']>=u['disk_needed']>0 and u['inode_needed']>0
assert 0<u['seconds']<=86400 and time.time()+u['seconds']>=u['handoff_by']
pc.prestage()
for path,pin in pins.items():print(path,pin)
print('original fixed path hashes',len(pins),'tree',len(m),'bundle',len(bundle))
for h,c in pc.code.items():
 raw=pc.stage(h,c)
 lines=raw.decode().splitlines()
 compile('\n'.join(lines[4:-1]),'synthetic_install','exec')
 payload=ast.literal_eval(lines[5].split('=',1)[1])
 data=json.loads(pc.zlib.decompress(pc.base64.b32decode(payload)))
 assert ast.literal_eval(lines[4].split('=',1)[1])[-1]==u
 assert all(pc.base64.b64decode(data['code/'+n])==b for n,b in c.items())
 assert c['FILES.json']==(a/('outer30_r2_'+h+'.json')).read_bytes()
 kit=pc.base64.b64decode(data['KIT24.json'])
 assert pc.wire(json.loads(kit))==kit
 print(h,'envelope in memory',len(raw),'code files',len(c)-1,pc.sha(c['FILES.json']),'KIT',len(json.loads(kit)))
print('PASS static paths and local prestage only. No event created. Eight future proofs synthetic. No SSH, credential check, live quota, prior-use or remote validation.')
