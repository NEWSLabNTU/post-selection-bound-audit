"""Owner-side, in memory only. No CLI, launch, input access or authority.
Caller supplies independently authenticated, immutable projections and pinned
original modules. Never persist return values or exceptions with private data.
"""
import re
from hashlib import sha256
from pathlib import PurePosixPath as Path

REQUEST='3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494'
PARENTS='48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9'
BILL='0dd129a9a2b1ad03c6ad037f96170452523d72e8d54b5d00d391eae0dc3846ff'
CELL='NDPNet'
ROLES=('native','cache','features')+tuple(r+'/'+s for s in
    ('20261006','20261007','20261008') for r in ('manifest','stream'))
KEYS=('cell','purpose','attempt','domain','sequence')
WALL=86400*10**9
def require(v,k):
    if not v:raise ValueError(k)
def digest(b):return sha256(b).hexdigest()
def pin(s):return type(s) is str and re.fullmatch('[0-9a-f]{64}',s) is not None
def integral(n,m=0):return type(n) is int and n>=m
def absolute(x):
    return type(x) is str and x.startswith('/') and not x.startswith('//') and str(Path(x))==x and '..' not in Path(x).parts
def members(g,witness,terms,epoch,last_check_ns):
    """Compare signed objects already decoded with unique keys. No signer here.
    witness mirrors files, proofs and the two admin references independently.
    Existing issuer.authorize and keeper checks remain mandatory.
    """
    require(type(epoch) is str and epoch and g['epoch']==witness['epoch']==epoch
            and g['purpose']=='P12-NDPNet-F0-29' and g['request_sha']==witness['request_sha']==REQUEST,'scope')
    row=terms['confirmed_row']
    require(type(row) is tuple and len(row)==5 and row[:3]==(CELL,86400,34359738368)
            and list(row)==g['confirmed_row'] and all(integral(v,1) for v in row[1:]+tuple(g['confirmed_row'][1:])),'allocation')
    a,b,c=(g[k] for k in ('valid_from_ns','admitted_ns','valid_until_ns'))
    require(all(integral(x) for x in (a,b,c,last_check_ns)) and a<=b and row[3]<=b<row[4]
            and b<=last_check_ns and last_check_ns+WALL<=c,'coverage')
    for k in ('reference','landing'):
        require(absolute(g[k]) and pin(g[k+'_sha']) and g[k]==witness[k] and g[k+'_sha']==witness[k+'_sha'],'original')
    for k in ('files','proofs'):
        require(set(g[k])==set(ROLES) and g[k]==witness[k],'independent')
    paths={g[k] for k in ('reference','landing','observer')}
    require(len(paths)==3 and absolute(g['observer']),'path')
    ids=set()
    for role in ROLES:
        f,p=g['files'][role],g['proofs'][role]
        v=f['id']
        require(type(v) is list and len(v)==4 and all(type(i) is int for i in v)
                and all(type(i) is int for i in witness['files'][role]['id'])
                and tuple(v[:2]) not in ids and absolute(f['path']) and f['path'] not in paths,'identity')
        paths.add(f['path'])
        ids.add(tuple(v[:2]))
        require(pin(f['sha256']) and f['sha256']==p['sha256'] and p['epoch']==epoch
                and p['isolated_no_label'] is True and witness['proofs'][role]['isolated_no_label'] is True,'member')
        keys={'source','receipt','readback'} if role.startswith('manifest/') else set()
        require(set(p['embedded'])==keys and all(pin(q['sha256']) and q['isolated_no_label'] is True and
                witness['proofs'][role]['embedded'][k]['isolated_no_label'] is True
                for k,q in p['embedded'].items()),'nested')
    return ROLES

def five(control,trust,issuer_pin,original_pair,locks,bill):
    """Future holder only. Pass the original C1228 module. Assembly reads
    original ordinary admin citations via C1247, never the grant or members."""
    require(digest(bill)==BILL and pin(issuer_pin),'bill')
    assembled=control.assemble_private(issuer_pin,*trust)
    return control.overlay(assembled,original_pair,locks,bill)

def shape(bill,table):
    require(digest(bill)==BILL and digest(table)==PARENTS,'lists')
    slots={p for k,_,p,_ in (r.split('\t') for r in bill.decode('ascii').splitlines()) if k=='private'}
    parent={p:h for _,p,h in (r.split('\t') for r in table.decode('ascii').splitlines()[1:])}
    require(len(slots)==5 and len(parent)==3 and slots.isdisjoint(parent),'separate')
    return slots,parent

def charge(unit,caps,grant_cap,extra,*,reflected=False):
    """One volume. All five newly charged or all already reflected.
    extra = independently bounded outstanding bytes/inodes beyond these.
    Observer requires one writer, one reader and serial atomic replacement."""
    require(integral(unit,1) and type(reflected) is bool and len(caps)==5
            and all(integral(k,1) for k in caps) and integral(grant_cap,1),'bounds')
    require(type(extra) is tuple and len(extra)==2 and all(integral(n) for n in extra),'external')
    sizes=(() if reflected else tuple(caps))+(grant_cap,65536,65536,65536)
    return sum((n+unit-1)//unit*unit for n in sizes)+extra[0],len(sizes)+extra[1]

def key(d):
    k=tuple(d[n] for n in KEYS)
    require(k[0]==CELL and all(type(s) is str and s.strip() for s in k[:4]) and integral(k[4],1)
            and k[1]!='install55' and k[2]!='ND29O-SW01' and k[3:]!=('ND29O-local',1),'index')
    return k

def route(bill,table,parent_readback,locks,installed,root,entry,grant_size,caps,grant_cap,index):
    """Original owner verifies deployment independently. No reading the tree.
    installed maps each private T5-relative name to (digest,size)."""
    key(index)
    slots,parent=shape(bill,table)
    require(parent_readback==parent,'parent')
    require(set(locks)==set(installed)==set(caps)==slots,'slots')
    require(absolute(root) and integral(grant_cap,1) and integral(grant_size,1) and grant_size<=grant_cap,'bound')
    for n in slots:
        h,size=installed[n]
        require(pin(h) and h==locks[n],'lock')
        require(integral(size,1) and integral(caps[n],1) and size<=caps[n],'size')
    n,=[n for n in slots if n.endswith('/entry_n.py')]
    require(entry==(str(Path(root)/n),locks[n]),'entry')
    return entry

def parent_args(U,terms,runtime,entry,attempt):
    """C6615 section C. Pass the result once to U.parent in the trusted owner.
    No side effects, no resource acquisition or call to another parent."""
    return (CELL,runtime,entry,attempt,terms['sample'],U.b.Envelope(**terms['scope']),
            tuple(U.b.Need(**v) for v in terms['chosen']),terms['confirmed_row'])

def settled_key(local,global_index,expected,report,worker_exit,parent_exit,wrapper_exit):
    k=key(local)
    require(k==key(global_index),'link')
    require(expected['host']=='10.4.42.241' and all(type(v) is int and v==0 for v in
            (expected['rc'],worker_exit,parent_exit,wrapper_exit,report['worker_exit'])),'exit')
    return k

def close(control,desk,parts,expected,local,global_index,terms,end,limits,report,
          *,worker_exit,parent_exit,wrapper_exit):
    """After original wait, protected observer, exact request/response and
    process linkage checks. No second wait, data exposure or release."""
    k=settled_key(local,global_index,expected,report,worker_exit,parent_exit,wrapper_exit)
    require(control.reconcile(parts,expected,local,global_index) is True,'transport')
    flags=desk.nd_limits(terms['confirmed_row'],end,limits,report)
    return desk.close_index(key(global_index),k,wrapper_exit=wrapper_exit,parent_exit=parent_exit,
                            worker_exit=worker_exit,flags=flags)
