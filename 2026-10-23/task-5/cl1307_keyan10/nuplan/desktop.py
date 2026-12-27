"""Read-only disposition of an already authenticated O4 first attempt (241 B).
Does not open a run, write the exclusive PC log, authorize reuse or issue a release.
The custodian records O4 at the first public event, before waiting for the outer result."""
import hashlib,csv,io,json
def ok(x):
    if not x:raise ValueError('O4 hold')
def digest(b):return hashlib.sha256(b).hexdigest()
def arguments(raw,seed,sign,owner,expected):
    ok(digest(raw)==expected and seed in (20261006,20261007,20261008))
    rows=list(csv.reader(io.StringIO(raw.decode('ascii')),delimiter='\t'))
    ok(rows[0]==['seed','sign_sha256','owner_sha256'])
    row=[str(seed),digest(sign),digest(owner)]
    ok([r for r in rows[1:] if r[0]==str(seed)]==[row])
    o=json.loads(owner)
    ok(o['seed']==seed and o['scope']=='CL1206_DEV_BLIND_FIT_ONLY' and o['sign_sha256']==row[1])
    return row
def first_event(prior,evidence):
    if prior is not None:return prior
    if evidence.status=='SUCCESS':
        return ('SUCCESS_LOCKED',evidence.attempt,evidence.receipt_sha)
    if evidence.indeterminate:return ('UNKNOWN_LOCKED',evidence.attempt,None)
    return None
def reconcile(pre,lock,server,desktop):
    # Never release the first success or an indeterminate attempt, even after a conflict.
    result=dict(locked=True,first=lock,status='HOLD',independent_immutable=False,reuse=False)
    try:
        ok(lock and lock[0]=='SUCCESS_LOCKED' and lock[1]==pre.attempt=='wf%d_a01'%pre.seed)
        ok(pre.seed in (20261006,20261007,20261008) and pre.pc.role=='科研（10）')
        ok(pre.pc.session!=pre.executor and pre.pc.exclusive_access_verified)
        ok(pre.approved and pre.code_verified and pre.precommitted and pre.operationally_admitted)
        ok(desktop.complete and not desktop.conflict and desktop.access_matched and desktop.times_matched)
        ok(server.public_authenticated and server.public_sha==lock[2]==desktop.public_sha)
        ok(server.public_attempt==pre.attempt and server.public_seed==pre.seed)
        a,c,t=[json.loads(x) for x in (server.intent,server.child,server.terminal)]
        ok(digest(server.intent)==c['intent_sha']==t['intent_sha'])
        ok(digest(server.child)==t['child_record_sha'])
        ok(a['state']=='BEFORE_SPAWN' and c['state']=='SPAWNED' and t['state']=='EXIT_ZERO')
        ok(c['pid']==t['pid']>0 and a['parent']==c['parent']==t['parent']>0)
        for x in (a,c,t):
            ok(x['attempt']==pre.attempt and x['host']=='newslab-server-241')
            ok(x['args']==pre.args and x['args_sha']==pre.args_sha and x['script_sha']==pre.script_sha)
            ok(x['ticket_sha']==pre.ticket_sha)
        ok(a['utc_s']<=c['utc_s']<=t['utc_s'])
        ok(t['archive_declaration']=='DECLARED' and t['wait_status']==t['exit_code']==0 and t['signal'] is None)
        ok(server.authenticated and desktop.outer_sha==digest(server.terminal))
        ok(desktop.durable_readback and desktop.prelog_sha==pre.digest)
        result['status']='ACCOUNTED_DECLARATION_ONLY'
    except (AttributeError,IndexError,KeyError,TypeError,ValueError,UnicodeError):pass
    return result
