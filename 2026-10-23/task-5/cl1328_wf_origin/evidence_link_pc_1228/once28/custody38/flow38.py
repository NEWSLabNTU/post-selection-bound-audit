"""Review-only core. No filesystem, OS credential installation, process or network.
The store and issuer are contracts for the ORIGINAL audited wrapper. No real adapters
are included. Never turn the synthetic store or an operator assertion into authority.
"""
from hashlib import sha256
import json

ORDER='84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4'
PURPOSE='765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292'
REQ='914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
JOB='WF-MAIN-CL1313-a01'
HOST='10.4.42.241'
NAMES=('request.txt','stdout.txt','stderr.txt','meta.json','index.jsonl')
PUBLIC=('n','host','start','end','rc')
SCOPE=(ORDER,PURPOSE,OP,JOB,HOST,'thsxw','SUMMARY',REQ,120)
FLAGS=('operator_authenticated','custody_verified','role_verified','route_restored',
       'separate_slot','unused','no_inflight','revision_approved','not_revoked','local_audit_safe')
class Hold(Exception):pass
def must(v):
    if not v: raise Hold()
def digest(b):return sha256(b).hexdigest()
def win(text):return text.replace('\n','\r\n').encode('utf8')
def line(obj):return win(json.dumps(obj)+'\n')
def ticket(t):
    # Not a credential verifier. Only takes the result from the separate trusted issuer.
    must(t['scope']==SCOPE and all(t[k] is True for k in FLAGS))
    must(type(t['n']) is int and t['n']>0)
    must(type(t['principal']) is str and bool(t['principal']))
    must(type(t['lease']) is str and bool(t['lease']))
    return t['n'],t['principal'],t['lease']

def number(nums,n):
    # Count all directories as in the wrapper. An unparseable entry is not a free slot.
    must(all(type(x) is int and x>=0 for x in nums))
    must(type(n) is int and n==len(nums)+1 and n not in nums)

def owner_only(x,sid,kind):
    # Provider must return EVERY ACE and the actual protected DACL from the same live handle.
    must(x['owner']==sid and x['kind']==kind and x['protected'] is True)
    must(x['aces']==(('ALLOW',sid,'FULL','OI|CI' if kind=='dir' else 'NONE'),))
    must(all(x[k] is True for k in ('bound_parent','not_reparse','canonical','handle_pinned','non_inheritable')))
    must(kind=='dir' or (type(x['links']) is int and x['links']==1))
    must(type(x['id']) is str and bool(x['id']))
    return x['id']

def identities(box,n,sid):
    must(box.name==('%04d_%s'%(n,HOST)) and box.names()==NAMES)
    ids=(owner_only(box.info(''),sid,'dir'),)+tuple(owner_only(box.info(k),sid,'file') for k in NAMES)
    must(len(set(ids))==len(ids))
    return ids

def retained(box,key,b):
    must(type(b) is bytes)
    box.write_flush_once(key,b)
    must(box.read_same_handle(key)==b)

def prepare(store,issued,req):
    n,sid,lease=ticket(issued)
    must(type(req) is bytes and digest(req)==REQ)
    must(store.safe_parent() is True and store.current()==issued)
    number(store.numbers(),n)
    must(store.current()==issued)
    # One exclusive record and fresh protected child, all empty files created under protection.
    # No open-existing fallback. Provider retains a consumed reservation across errors.
    box=store.reserve_new(lease,n,sid,NAMES)
    ids=identities(box,n,sid)
    must(all(box.empty(k) is True for k in NAMES))
    number(store.prior_numbers_excluding_own_id(ids[0]),n)
    retained(box,'request.txt',win(req.decode('utf8')))
    must(identities(box,n,sid)==ids and store.safe_parent() is True and store.current()==issued)
    # Final check and mark-issued under the same held lock, before and only before SSH.
    must(store.consume_once(lease,n,ids) is True)
    return box,ids

def deposit(store,issued,box,ids,meta,so,se):
    # Original wrapper builds meta and retains its true inner rc. Never echo either stream.
    n,sid,lease=ticket(issued)
    must(meta['n']==n and meta['host']==HOST and meta['request_sha256']==REQ)
    must(type(meta['n']) is int and (type(meta['rc']) is int or meta['rc']=='timeout'))
    must(type(meta['start']) is str and type(meta['end']) is str)
    must(set(meta)==set(PUBLIC)|{'stdout_sha256','stderr_sha256','request_sha256'})
    must(meta['stdout_sha256']==digest(so) and meta['stderr_sha256']==digest(se))
    # Try each independent original artifact once. A failed write cannot be a successful receipt.
    partial=False
    for key,b in (('stdout.txt',so),('stderr.txt',se),('meta.json',win(json.dumps(meta,indent=1))),
                  ('index.jsonl',line(meta))):
        must(identities(box,n,sid)==ids and store.holds(lease,ids) is True)
        try:retained(box,key,b)
        except OSError:partial=True
    must(not partial and identities(box,n,sid)==ids and store.holds(lease,ids) is True)
    # Only typed, non-sensitive original wrapper administrative fields in the shared index.
    must(store.safe_parent() is True)
    must(store.append_admin_once(line({k:meta[k] for k in PUBLIC})) is True)

def outer(argv,expected,run,discard):
    # Real caller must bind expected independently to the signed original command and discard
    # to subprocess.DEVNULL. Test double supplies neither a real runner nor an actual argv.
    must(tuple(argv)==expected)
    p=run(argv,stdin=discard,stdout=discard,stderr=discard,check=False)
    must(p.stdout is None and p.stderr is None and type(p.returncode) is int)
    return p.returncode

def finish(store,issued,req,outer_rc,inspect,validate):
    n,sid,lease=ticket(issued)
    must(type(outer_rc) is int)
    # Originating supervisor records the true wrapper return even when the receipt is partial.
    must(store.record_outer_once(lease,n,outer_rc) is True)
    must(outer_rc==0 and digest(req)==REQ)
    box,ids=store.committed_once(lease,n)
    def check():
        must(identities(box,n,sid)==ids and store.holds(lease,ids) is True)
    def get(key,cap):
        check()
        b=box.read_same_handle(key)
        must(type(b) is bytes and len(b)<=cap)
        return b
    must(get('request.txt',2**20)==win(req.decode('utf8')))
    m=get('meta.json',8192)
    meta=json.loads(m)
    must(get('index.jsonl',8192)==line(meta))
    must(type(meta['n']) is int and meta['n']==n and meta['host']==HOST and meta['request_sha256']==REQ)
    must(type(meta['rc']) is int and meta['rc']==0)
    must(store.admin_matches(lease,line({k:meta[k] for k in PUBLIC})) is True)
    so=get('stdout.txt',262144)
    se=get('stderr.txt',65536)
    hit=[]
    def same(rows):
        must(validate(rows) is True)
        hit.append(any(row[0]=='VALUE' for row in rows))
        return True
    must(inspect(n,REQ,outer_rc,'SUMMARY',req,m,so,se,same)=='RESTRICTED_WIRE_ONLY')
    check()
    must(len(hit)==1 and store.finalize_once(lease,n,ids) is True)
    return ('RESTRICTED_WIRE_ONLY',hit[0])
