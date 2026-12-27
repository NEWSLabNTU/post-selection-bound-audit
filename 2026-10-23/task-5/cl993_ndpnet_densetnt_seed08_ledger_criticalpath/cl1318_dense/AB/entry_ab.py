"""Only A-source, A-intake and B. Original supervisor calls one role after review.
The out-of-band authenticated release is mandatory. No CLI, daemon or launch on import."""
from pathlib import Path
import os,sys,socket,pwd,stat
from bridge import controller,downstream,reader,origin,admission,transfer,channel
from bridge.controller import ROOT,KEYS,root_identity,ident
from bridge.transfer import need,sha,pinned,SEEDS,SIZE,names
from registry_ab import Registry, A,I,B,folder
from dense_drive import DenseRoutes,PROFILE
from profile13 import ROUTE,LIMITS,FOLLOW
from capacity_ab import current

HOSTS={A:'newslab-118-server',I:'newslab-server-241',B:'newslab-server-241'}
ROLE_HOST={A:'118',I:'241',B:'241'}
PY={A:'/usr/bin/python3',I:'/usr/bin/python3',
    B:'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}

def verify_file(path,h):
    pinned(h)
    p=Path(path)
    need(p.is_absolute() and p.resolve(strict=True)==p and p.is_file())
    need(sha(p.read_bytes())==h)

class Admin:
    """Site-private adapter over an authenticated, out-of-band release context.
    authority is the original parent, not information supplied by the transfer peer."""
    def __init__(self,authority,role,p,e):
        self.authority=authority
        self.journal_fd=authority.registry_parent_fd
        self.role=role
        self.plan=p
        self.e=e
        self.pinned=authority.admin_pin(role)
        pinned(self.pinned)
        need(ident(e)==self.pinned and e['plan']==ident(p))
        need(e['journal']==folder(self.journal_fd))
        need(e['host']==ROLE_HOST[role] and e['hostname']==socket.gethostname()==HOSTS[role])
        need(pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
        need(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
        need(sys.executable==PY[role] and e['interpreter']==PY[role])
        verify_file(Path(sys.executable).resolve(strict=True),e['python_sha'])
        need(p['root']==ROOT and p['model']=='DenseTNT' and p['stage']==role)
        need(e['entry']==p['entry'] and e['code']==p['code'] and e['review']==p['review'])
        need(e['scope']==p['scope'] and e['evidence']==p['evidence'] and e['environment']==p['environment'])
        need(e['host_identity']==p['host_identity'] and e['runtime']==ident(e['runtime_files']))
        need(e['entry']==sha(Path(__file__).read_bytes()))
        need(e['code']==ident(e['code_files']))
        for path,h in e['code_files'].items():verify_file(path,h)
        need(e['runtime_files'] and e['host_identity']==authority.host_attestation())
        need(e['chain']==p['chain'] and e['attempt']==p['attempt'])
        need(e['registry_parent_stat']==folder(self.journal_fd))
        need(e['route']==p['route']==ROUTE and e['followup']==FOLLOW)
        if role in (A,I):
            need(p['limits']==list(LIMITS) and p['profile']==PROFILE and p['io_timeout']==authority.release['timeout'])
            need(all(k not in p for k in ('ports','link_sha','tls_profile')))
            need(e['profile']==PROFILE and e['pair']==p['pair'] and p['io_timeout']>0)
            need(e['paired_plans'][role]==ident(p))
        else:
            need(e['A_close']['no_hold'] is True)
            need(e['basis']==p['basis'] and set(p['intakes'])==set(KEYS))

    def approved_admin_record(self,r):
        need(r==self.role)
        return self.e
    def authenticated_admin_pin(self,r):
        need(r==self.role)
        return self.pinned

    def original_unspent(self,r,pin):
        need(self.role==r and pin==self.e['plan'])
        return self.authority.verify_original_register(self.e['prior_receipt'],r,pin) is True

    def check_loaded_members(self,role,manifest,entry,runtime):
        need(role==self.role and (manifest,entry,runtime)==(self.e['code'],self.e['entry'],self.e['runtime']))
        members=self.e['code_files']
        for m in (sys.modules[__name__],sys.modules['operator_ab'],sys.modules['registry_ab'],sys.modules['dense_drive'],
                  sys.modules['profile13'],
                  sys.modules['capacity_ab'],controller,downstream,reader,origin,admission,transfer,channel):
            path=str(Path(m.__file__).resolve(strict=True))
            verify_file(path,members[path])
        if role in (A,I):
            for name in ('sealed','vault','site_parent','pair_admin'):
                path=str(Path(sys.modules[name].__file__).resolve(strict=True))
                verify_file(path,members[path])
        for name,rec in self.e['runtime_files'].items():
            need(name in sys.modules and Path(sys.modules[name].__file__).resolve(strict=True)==Path(rec['path']))
            verify_file(rec['path'],rec['sha256'])
        return self.authority.verify_original_register(self.e['loaded_receipt'],role,runtime) is True

    def confirm_peer_release(self,plans,route,pairs):
        need(self.role in (A,I) and set(plans)=={A,I} and plans[A]!=plans[I])
        need(plans==self.e['paired_plans'] and pairs==self.e['pair'] and self.e['route']==route)
        return self.authority.confirm_admin_pair(plans,route,pairs,PROFILE) is True

    def effective_remaining_quota(self,root,pin):
        need(self.role==I and root==ROOT and pin==self.e['quota_receipt'])
        row=current()[0]
        need(row['site_criterion'] and row['path']==str(Path(ROOT).parent))
        need(row['block']==self.e['granule'])
        need(Path(ROOT).stat().st_dev==Path(row['path']).stat().st_dev)
        # A separate imposed budget, if any, still limits the raw availability.
        return self.limit(row,pin)

    def limit(self,row,pin):
        cap=self.authority.remaining_commitment_limit(row['path'],pin)
        need(type(cap) is int and cap>0)
        return min(cap,row['available'])

    def verify_paired_exits(self,a):
        need(self.role==B and a==self.e['A_close'])
        need(set(a['acks'])==set(KEYS) and a['source_exit']==a['intake_exit']==0)
        return self.authority.confirm_outer_receipts(a) is True

    def no_provider_attached(self):
        return self.role==B and self.authority.unlabelled_only() is True

    def observe(self):
        e=self.e
        o={k:e[k] for k in ('scope','authority','review','entry','environment','evidence','code',
                             'attempt','runtime','host','host_identity')}
        o['user']=pwd.getpwuid(os.getuid()).pw_name
        rows=current()
        need(all(v['site_criterion'] and v['block']>0 and v['free_inodes']>0 for v in rows))
        if self.role==A:
            need(len(rows)==2 and [p.parent.as_posix() for p in origin.MAIN]==[v['path'] for v in rows])
            for v,l in zip(rows,e['source_reserve'],strict=True):
                need(self.limit(v,e['quota_receipt'])>=l['bytes']>0 and v['free_inodes']>=l['inodes']>0)
        elif self.role==I:
            root=transfer.private_root(ROOT)
            need(not any(root.iterdir()))
            v=rows[0]
            o.update(exclusive_empty_private_root=ROOT,root_identity=root_identity(root),
                     remaining_quota=self.effective_remaining_quota(ROOT,e['quota_receipt']),
                     available=v['available'],free_inodes=v['free_inodes'],block=v['block'])
            need(o['root_identity']==e['target_identity'])
        else:
            root=transfer.private_root(ROOT)
            need(root_identity(root)==e['A_close']['root'])
            need({p.name for p in root.iterdir()}=={x for s in SEEDS for x in names(s)})
            o['provider_absent']=self.no_provider_attached()
        return o

def operate(authority,role,plan,evidence,*,secure=None,basis=None,adapter=None):
    """Call only with the approved parent already holding the administrative custody."""
    need(role in HOSTS)
    ctx=Admin(authority,role,plan,evidence)
    obs=ctx.observe()
    reg=Registry(ctx,role,plan,obs)
    try:
        if role==B:
            need(secure is None and basis is not None and adapter is not None)
            result=downstream.b4(reg,plan,obs,adapter,basis)
        else:
            need(secure is not None and basis is None and adapter is None)
            result=controller.b3(reg,role,plan,obs,DenseRoutes(plan,secure))
        pinned(result)
        need(reg.fd is not None and not reg.seq)
        return result
    finally:
        reg.close()
