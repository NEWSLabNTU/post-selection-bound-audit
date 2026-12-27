"""CL1308 static interface. No CLI, issuer, store, SSH or desktop writer.
Only the reviewed original bootstrap can supply authenticated snapshots and modules.
The PC custodian runs observe/close separately from the 241 caller.
"""
import calendar, time, csv, hashlib, io, json, re
from types import SimpleNamespace as NS

SEEDS = (20261006, 20261007, 20261008)
BASE = '/home/thsxw/cl788/wf1302b'
HOST = 'newslab-server-241'
RUNTIME={'cublas_workspace_config': ':4096:8', 'cuda': '12.8', 'cuda_visible_devices': '0', 'device': 'cuda:0', 'device_name': 'NVIDIA GeForce RTX 5090', 'numpy': '2.2.6', 'threads': 4, 'torch': '2.11.0+cu128'}
SCOPE = 'CL1206_DEV_BLIND_FIT_ONLY'
TABLE = '4ab83041fad58bf6d93eeab66544a5d857f00bc0226c5429444b32ef2a54c97c'
REAL = '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48'
SHELL = 'ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22'
INPUTS = ('features_manifest','folds_csv','ledger_header','ledger_index','cache_index','eval_window_list')

def require(ok):
    if not ok:
        raise ValueError('CL1308 hold')

def sha(raw):
    require(type(raw) is bytes)
    return hashlib.sha256(raw).hexdigest()

def pin(d):
    require(type(d) is str and re.fullmatch('[0-9a-f]{64}',d))
    return d

def attempt(s):
    require(type(s) is int and s in SEEDS)
    return 'wf%d_a01' % s

def arguments(sign, owners):
    # Authenticated bytes supplied after future issuance. Never copy old rows.
    require(set(owners)==set(SEEDS))
    rows=['seed\tsign_sha256\towner_sha256']
    for s in SEEDS:
        rows.append('%d\t%s\t%s' % (s,sha(sign),sha(owners[s])))
    return ('\n'.join(rows)+'\n').encode('ascii')

def bind(x, modules):
    # x = authenticated CL1307 snapshot plus owners, recheck, unbound_real,
    # final_unlock_hashes, ticket, runtime_pins. No file paths accepted from argv.
    s=x.seed
    name=attempt(s)
    require(sha(x.recheck)==TABLE and sha(x.unbound_real)==REAL)
    require(x.owner==x.owners[s] and x.arguments==arguments(x.sign,x.owners))
    name2,args,outer_sha=modules.verify_binding.verify(x,modules.desktop)
    require(name2==name)
    decode=modules.verify_binding.decode
    b,u,t=map(decode,(x.binding,x.unlock,x.sign))
    require(set(t['systems'])==set(map(str,SEEDS)) and t.get('shell',SHELL)==SHELL)
    require([t['python'],t['packages']]==x.runtime_pins)
    require(b['fixture'] is None and b['inputs']['split']=='dev')
    require((b['publish_delay_s'],b['publish_period_s'],b['max_runtime_s'])==(900,900,28800))
    require(b['runtime']==RUNTIME)
    require(u['draft'] is False and u['registration_path']==x.approved_plan_path)
    require(u['phrase']=='DEV-UNBLIND:scoring:'+sha(x.registration))
    require(x.approved_plan_path.startswith(BASE+'/') and not {'','.','..'} & set(x.approved_plan_path[len(BASE)+1:].split('/')))
    require(x.code['launch/blindfit_launch.sh'] and sha(x.code['launch/blindfit_launch.sh'])==SHELL)
    require(x.ticket and x.sign and x.decision and x.registration)
    require(b['labels']['unlock_sha256']==sha(x.unlock))
    rows=list(csv.DictReader(io.StringIO(x.recheck.decode('utf-8-sig')),delimiter='\t'))
    require(len(rows)==len(x.code)==43 and set(x.code)=={r['member'] for r in rows})
    require(tuple(r['member'] for r in rows)==modules.codefiles.CODE_FILES)
    # Verify final realbind as the three substitutions in the fixed draft, in seed order.
    draft=x.unbound_real
    require(draft.count(b"'UNBOUND'")==3 and set(x.final_unlock_hashes)==set(SEEDS))
    for seed in SEEDS:
        d=t['systems'][str(seed)]
        unlock=pin(x.final_unlock_hashes[seed])
        require(d['unlock']==unlock)
        draft=draft.replace(b"'UNBOUND'",repr(unlock).encode('ascii'),1)
    require(x.code['cl449/realbind.py']==draft)
    require(modules.realbind.real_binding_ok(b,BASE+'/runs/'+str(s)) is True)
    manifest=b''
    for row in rows:
        n=row['member']
        actual=sha(x.code[n])
        if n!='cl449/realbind.py':
            require(actual==row['candidate_sha'])
        manifest+=('%s  %s\n'%(actual,n)).encode('ascii')
    require(sha(manifest)==x.verified_code_manifest)
    return dict(attempt=name,seed=s,host=HOST,args=args,args_sha=sha(x.arguments),
                ticket_sha=sha(x.ticket),script_sha=SHELL,outer_sha=outer_sha,
                manifest=sha(manifest),binding=sha(x.binding),launcher=sha(x.launcher),
                registration=sha(x.registration),scope=SCOPE)

def prior_gate(site, x, ident):
    # Original authorized controller authenticates the order and all accounting links.
    chain=site.authenticated_prior_closures(ident)
    require(len(chain)==SEEDS.index(x.seed) and site.no_unresolved_or_prior_attempt(ident) is True)
    previous=None
    for seed,entry in zip(SEEDS,chain):
        require(entry.attempt==attempt(seed) and entry.seed==seed and entry.previous==previous)
        require(entry.status=='ACCOUNTED_DECLARATION_ONLY' and entry.first=='SUCCESS_LOCKED')
        require(entry.args_sha==ident['args_sha'] and entry.manifest==ident['manifest'])
        require(entry.conflict is False and entry.closed is True)
        require(site.verify_predecessor(entry,ident) is True)
        previous=pin(entry.digest)
    require(site.verify_order_condition(ident,previous) is True)

class Custody:
    """Adapter for the three callbacks used by the exact CL1306 outer."""
    def __init__(self,site,x,ident):
        self.site,self.x,self.ident,self.step=site,x,ident,0
    def authenticated_inputs(self,name):
        require(self.step==0 and name==self.ident['attempt'])
        self.step=1
        return self.x.arguments,self.x.ticket
    def verify_directory_and_ticket(self,info,identity,ticket):
        require(self.step==1 and ticket==self.x.ticket)
        require(all(identity[k]==self.ident[k] for k in
                    ('attempt','host','args','args_sha','script_sha','ticket_sha')))
        require(self.site.match_exclusive_exit_directory(BASE+'_exit',info,self.ident) is True)
        self.step=2
        return True
    def consume_and_arm(self,identity,ticket):
        require(self.step==2 and ticket==self.x.ticket)
        self.step=3
        return self.site.consume_once_with_desktop_armed(self.ident,pin(identity['intent_sha']),
                                                        identity['parent'],ticket) is True

def call_one(site,seed):
    """Future trusted host call. No looping, continuation, or success decision here."""
    x,m=site.authenticated_snapshot_and_fixed_modules(attempt(seed))
    require(x.seed==seed)
    ident=bind(x,m)
    prior_gate(site,x,ident)
    require(site.verify_actual_tree_runtime_roots_and_order(x,m,ident) is True)
    require(m.outer.ARGS_SHA==ident['args_sha'] and m.outer.SH_SHA==SHELL)
    require(str(m.outer.BASE)==BASE and str(m.outer.OUT)==BASE+'_exit')
    require(site.verify_desktop_precommit_and_live_watcher(ident) is True)
    return m.outer.run_once(Custody(site,x,ident),str(seed))  # PENDING even on zero

def unique_fields(items):
    fields=dict(items)
    require(len(fields)==len(items))
    return fields

def observe(pc,desktop,pre,public):
    """Custodian event path, armed before spawn, independent of blocking waitpid.
    public is authenticated transport bytes or None on uncertainty, never a polled private file.
    """
    prior=pc.first_for(pre.attempt)
    try:
        require(pc.authenticated_public_event(pre,public) is True)
        r=json.loads(public,object_pairs_hook=unique_fields)
        require(r['launch_id']==pre.attempt and r['system']==pre.seed)
        require(r['schema']=='cl449-blindfit-receipt-v1' and r['status'] in ('SUCCESS','FAILED','REFUSED'))
        e=NS(status=r['status'],attempt=pre.attempt,receipt_sha=sha(public),indeterminate=False)
    except Exception:
        e=NS(status=None,attempt=pre.attempt,receipt_sha=None,indeterminate=True)
    lock=desktop.first_event(prior,e)
    # An authenticated public success is locked before ANY archival or field validation.
    # Non-success events also block another invocation pending O4 disposition.
    if lock is None:lock=('NON_SUCCESS_HOLD',pre.attempt,e.receipt_sha)
    require(pc.preserve_first_or_hold(pre,prior,lock,e) is True)
    return lock

def close(pc,pre,server,ledger,public):
    """Read-only disposition at the PC. Any error holds the original number.
    ledger is an authenticated summary owned by the desktop custodian.
    """
    held=dict(status='HOLD',locked=True,reuse=False,independent_immutable=False)
    try:
        lock=pc.first_for(pre.attempt)
        require(lock==('SUCCESS_LOCKED',pre.attempt,sha(public)))
        x,m=pc.authenticated_snapshot_and_fixed_modules(pre.attempt)
        ident=bind(x,m)
        require(pc.match_precommit(pre,ident,ledger,server,public) is True)
        require(pre.attempt==ident['attempt'] and pre.seed==x.seed)
        for k in ('args','args_sha','script_sha','ticket_sha'):
            require(getattr(pre,k)==ident[k])
        require(pre.pc.role=='科研（10）' and pre.pc.session and pre.executor and pre.pc.session!=pre.executor)
        require(all(v is True for v in (pre.approved,pre.precommitted,pre.code_verified,
            pre.operationally_admitted,pre.pc.exclusive_access_verified,server.authenticated,
            server.public_authenticated,ledger.complete,ledger.access_matched,ledger.times_matched,
            ledger.durable_readback)) and ledger.conflict is False)
        pin(pre.digest)
        decode=m.verify_binding.decode
        r=decode(public)
        b=decode(x.binding)
        require(r['schema']=='cl449-blindfit-receipt-v1' and r['entry_version']=='cl1025-wf-blindfit-1.0')
        require(r['system']==x.seed and r['launch_id']==pre.attempt and r['status']=='SUCCESS')
        require(all(type(r[k]) is int and r[k]==0 for k in ('exit_status','nonfinite_flag')))
        require(r['code_manifest_sha256']==ident['manifest'] and r['binding_sha256']==ident['binding'])
        require(r['input_sha256']=={k:b['inputs'][k+'_sha256'] for k in INPUTS})
        require(r['h5_sha256']==pin(b['labels']['h5_sha256']))
        require(r['fold_counts_days_recordings_windows_replaceable']==b['expected_fold_counts'])
        pin(r['handoff_sha256'])
        slot=calendar.timegm(time.strptime(r['receipt_utc'],'%Y-%m-%dT%H:%M:%SZ'))
        require(public==m.receipt.build(pre.attempt,x.seed,'SUCCESS',ident['manifest'],ident['binding'],
            tuple(r['input_sha256'][k] for k in INPUTS),r['h5_sha256'],
            tuple(map(tuple,b['expected_fold_counts'])),r['p10_to_p3_fallbacks'],0,
            r['n6_1se_m'],r['handoff_sha256'],slot))
        for raw in (server.intent,server.child,server.terminal):
            v=decode(raw)
            require(v['schema']=='wf-outer-1' and type(v['parent']) is int and type(v['utc_s']) is int)
            if 'pid' in v:require(type(v['pid']) is int)
        t=decode(server.terminal)
        require(type(t['wait_status']) is int and type(t['exit_code']) is int)
        require(pc.verified_same_attempt_times_access_and_readback(pre,server,ledger,r) is True)
        result=m.desktop.reconcile(pre,lock,server,ledger)
        require(result['status']=='ACCOUNTED_DECLARATION_ONLY')
        return result
    except Exception:
        return held
