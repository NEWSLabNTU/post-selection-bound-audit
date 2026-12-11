"""Bound future inventory; pure validation/reconciliation, never ledger mutation.

Scope inventory and amounts are separate SHA-bound documents. Missing scopes,
unknown task lists or ceilings are not zero. Existing reservations stay in the
unchanged shared four gates; an exact task can appear in future OR ledger, not
both. This module does not authorize resuming or closing any task.
"""
from pathlib import PurePosixPath
from h5_contract import Rejected, bound, load


def natural(value, name, positive=False):
    if type(value) is not int or value < (1 if positive else 0):
        raise Rejected('unknown/invalid obligation bytes or count: '+name)
    return value


def task_key(row, artifact=False):
    names = ('task_id','stage','component','path' if artifact else 'output_root')
    values = tuple(row.get(n) for n in names)
    if any(type(x) is not str or not x for x in values):
        raise Rejected('incomplete obligation task identity')
    path = PurePosixPath(values[-1])
    if not path.is_absolute() or '..' in path.parts or str(path) != values[-1]:
        raise Rejected('canonical absolute obligation output path required')
    return values


def scope_names(cfg):
    if 'autobot_h5' not in cfg['budgets']: raise Rejected('missing AutoBot stage')
    return {'autobot_h5/train','autobot_h5/dev'} | {
        s+'/all_registered' for s in cfg['budgets'] if s != 'autobot_h5'}


def h5_ids(split, recordings):
    prefix = 'autobot_h5/'+split+'/'
    return [prefix+r+'/'+k for r in recordings for k in ('publication','runtime')] + [
        prefix+'@control', prefix+'@directories']


def validate_documents(scope, amounts, cfg, plan, registry, verify_evidence=bound):
    if scope.get('schema') != 'h5-future-scope-v1' or amounts.get('schema') != 'h5-future-amounts-v1':
        raise Rejected('future inventory schema')
    if scope.get('complete') is not True or amounts.get('complete') is not True:
        raise Rejected('future obligation inventory incomplete; unknown is not zero')
    if scope.get('stage_budgets') != cfg['budgets']:
        raise Rejected('frozen stage cap/fixed allowance mismatch')
    groups = scope['scopes']
    if len(groups) != len(scope_names(cfg)) or {g['id'] for g in groups} != scope_names(cfg):
        raise Rejected('future scope omitted/duplicated (train, dev, all registered stages required)')
    required = []
    for g in groups:
        ids = g.get('task_ids')
        if not isinstance(ids,list) or len(ids)!=len(set(ids)) or any(type(x)!=str or not x for x in ids):
            raise Rejected('unknown/duplicate obligation task list: '+g['id'])
        if not g.get('evidence'): raise Rejected('scope requires source evidence: '+g['id'])
        for b in g['evidence']: verify_evidence(b)
        if not ids:
            # A frozen explicit zero with a bound completion/closure reference,
            # never inferred from missing data or absent ledger rows.
            if not g.get('zero_remaining_evidence'): raise Rejected('empty scope without closure evidence')
            verify_evidence(g['zero_remaining_evidence'])
        if g['id'].startswith('autobot_h5/'):
            recs=g.get('recording_ids'); split=g['id'].split('/')[1]
            if not isinstance(recs,list) or not recs or len(recs)!=len(set(recs)) or any(type(x)!=str or not x for x in recs):
                raise Rejected('complete H5 recording roster required')
            if set(ids)!=set(h5_ids(split,recs)): raise Rejected('H5 publication/runtime/control/directory coverage')
            if split==plan['split'] and recs!=[r['recording_id'] for r in registry['recordings']]:
                raise Rejected('current registry order differs from budget roster')
        required.extend((g['id'],x) for x in ids)
    if len({x for _,x in required})!=len(required): raise Rejected('duplicate obligation ID across scopes')
    rows=amounts['tasks']
    if len(rows)!=len(required) or {(r['scope'],r['id']) for r in rows}!=set(required):
        raise Rejected('obligation omitted/extra/duplicated relative to independent scope inventory')
    current_scope='autobot_h5/'+plan['split']; external_keys=set(); external_paths=set()
    for r in rows:
        stage=r['scope'].split('/')[0]
        if r['stage']!=stage: raise Rejected('obligation stage mismatch')
        natural(r.get('ceiling_bytes'),r['id'],positive=True)
        if not r.get('amount_evidence'): raise Rejected('obligation ceiling needs source binding')
        for b in r['amount_evidence']: verify_evidence(b)
        if r['scope']==current_scope:
            suffix=r['id'].rsplit('/',1)[1]
            if suffix in ('publication','runtime'):
                if r['mode']!='CURRENT_RECORDING' or r['ceiling_bytes']!=plan['limits'][suffix+'_reserved_bytes']:
                    raise Rejected('current recording ceiling mismatch')
            elif suffix=='@control':
                if r['mode']!='CURRENT_CONTROL_POOL': raise Rejected('current control mode')
            elif suffix=='@directories':
                if r['mode']!='CURRENT_DIRECTORIES' or r['ceiling_bytes']!=plan['control']['directory_allowance_bytes']:
                    raise Rejected('current directory allowance mismatch')
            else: raise Rejected('current obligation kind')
            if r.get('task') is not None: raise Rejected('current identity computed from actual plan, not supplied')
        else:
            if r['mode']!='EXTERNAL_TASK': raise Rejected('external obligation identity unresolved')
            key=task_key(r.get('task',{}))
            if key[1]!=stage or key in external_keys or key[-1] in external_paths:
                raise Rejected('duplicate/conflicting external task or output')
            external_keys.add(key);external_paths.add(key[-1])
    return rows


def ledger_coverage(task, ceiling, sums, expected_token=None, allow_closed_runtime=False):
    """0 future only for exact, adequately funded reservation or committed task.

    No partial credit: a smaller ACTIVE/HELD reservation is not proof of enough
    capacity. A failed residual is not a completed external obligation. Current
    runtime CLOSED_RESIDUAL is accepted only after this run recorded its token;
    existing parent lifecycle remains the authority for normal close.
    """
    key=task_key(task)
    same=[r for r in sums['reservations'] if r['task_id']==key[0]]
    arts=[a for a in sums['artifacts'] if a['task_id']==key[0]]
    if any(task_key(r)!=key for r in same) or any(task_key(a,True)!=key for a in arts):
        raise Rejected('ledger identity collision: '+key[0])
    if len(same)>1 or len(arts)>1: raise Rejected('duplicate ledger obligation: '+key[0])
    if not same:
        if arts or expected_token is not None: raise Rejected('reservation/receipt disappeared: '+key[0])
        return ceiling, {'state':'UNRESERVED','task':task}
    r=same[0]
    if expected_token is not None and r['token']!=expected_token: raise Rejected('reservation token changed')
    natural(r['reserved_bytes'],'reserved',True);natural(r['actual_written_bytes'],'actual')
    if r['reserved_bytes']<ceiling: raise Rejected('obligation exceeds existing reservation')
    if r['state'] in ('ACTIVE','HELD'):
        if arts or r['actual_written_bytes']>r['reserved_bytes']: raise Rejected('active/artifact accounting conflict')
    elif r['state'] in ('COMMITTED','CLOSED_RESIDUAL'):
        if r['state']=='CLOSED_RESIDUAL' and not (allow_closed_runtime and expected_token is not None):
            raise Rejected('closed residual is not external future-work completion')
        if len(arts)!=1 or arts[0]['actual_allocated_bytes']!=r['actual_written_bytes']:
            raise Rejected('terminal reservation/artifact mismatch')
        natural(arts[0]['actual_allocated_bytes'],'artifact')
        if arts[0]['actual_allocated_bytes']>r['reserved_bytes']: raise Rejected('terminal allocation above reservation')
    else: raise Rejected('unsupported obligation state: '+str(r['state']))
    return 0, {'state':r['state'],'token':r['token'],'task':task,
               'accounted_by':'unchanged shared budget ledger terms, not future'}


class FutureInventory:
    def __init__(self, plan, registry, plan_sha, cfg):
        self.plan,self.registry,self.plan_sha=plan,registry,plan_sha
        scope=load(plan['future_scope']);amounts=load(plan['future_obligations'])
        self.rows=validate_documents(scope,amounts,cfg,plan,registry)
        self.consumed={};self.control=[]

    def recording_task(self,index,kind):
        return {'task_id':'h5-'+self.plan_sha[:16]+'-'+str(index)+'-'+kind,
                'stage':'autobot_h5','component':'autobot_h5_'+kind,
                'output_root':str(PurePosixPath(self.plan[kind+'_root'])/('%06d'%index))}

    def reserved(self,index,kind,receipt):
        key=(index,kind)
        if key in self.consumed or not receipt.get('token'): raise Rejected('duplicate/missing reserve receipt')
        self.consumed[key]=receipt['token']

    def control_reserved(self,task,receipt,size):
        if not receipt.get('token') or any(x['task']==task or x['token']==receipt['token'] for x in self.control):
            raise Rejected('duplicate/missing control reserve receipt')
        self.control.append({'task':task,'token':receipt['token'],'bytes':size})

    def forecast(self,sums,control_left,control_size,dirs_created):
        future={};evidence=[];claimed=set();paths=set()
        def account(task,ceiling,token=None,runtime=False):
            key=task_key(task)
            if key in claimed or key[-1] in paths: raise Rejected('obligation double charge/alias')
            claimed.add(key);paths.add(key[-1])
            n,proof=ledger_coverage(task,ceiling,sums,token,runtime)
            evidence.append(proof);return n
        current='autobot_h5/'+self.plan['split']
        positions={r['recording_id']:i for i,r in enumerate(self.registry['recordings'])}
        for row in self.rows:
            n=row['ceiling_bytes']
            if row['scope']!=current:
                n=account(row['task'],n)
            elif row['mode']=='CURRENT_RECORDING':
                parts=row['id'].split('/');i=positions[parts[2]];kind=parts[3]
                task=self.recording_task(i,kind);token=self.consumed.get((i,kind))
                n=account(task,n,token,kind=='runtime')
                # New attempt only. Accounting an old task is not resume permission.
                if n==0 and token is None: raise Rejected('current attempt task already exists')
            elif row['mode']=='CURRENT_CONTROL_POOL':
                maximum=self.plan['control']['maximum_files']
                if n!=maximum*control_size or control_left+len(self.control)!=maximum:
                    raise Rejected('control pool/consumption mismatch')
                for x in self.control:
                    if account(x['task'],x['bytes'],x['token'])!=0: raise Rejected('control reserve absent')
                n=control_left*control_size
            elif row['mode']=='CURRENT_DIRECTORIES':
                n=0 if dirs_created else n
            future[row['stage']]=future.get(row['stage'],0)+n
        return future,evidence
