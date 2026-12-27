"""The 08 order certificate under its new number, seen from 07. Receipts only, no ledger and no process of it is touched.
released: it closed. Any other end is never explained here: 07 keeps waiting until the mainline has judged that end to be
its own and the original custodian has placed PEER_JUDGED, which names the exact end record it judges."""
import os,json,re
from supervisor import need,sha,enc,read,HOME,D
BASE=HOME/'MT_CL1330_ORDER_CERT_08'
CODE=BASE.with_name(BASE.name+'_code')
def has(p):return os.path.lexists(p)
def closed(g):
    raw=read(BASE/'CLOSED');z=json.loads(raw)
    a=BASE/'certificate';start=read(a/'START');u=json.loads(start);v=json.loads(read(a/'CLOSED'))
    need(u['grant']==g['peer_grant'] and u['seed']=='08' and u['role']=='certificate')
    need(v['start']==sha(start) and v['role']=='certificate' and v['release'] is False)
    need(v['stages']==[json.loads(read(a/(x+'.exit'))) for x in ('produce','verify')] and [x['rc'] for x in v['stages']]==[0,0])
    need(v['totals']['windows']==5858 and v['totals']['actions']==148468)
    need(z['grant']==g['peer_grant'] and z['seed']=='08' and z['release'] is False and z['arms']==dict(certificate=v))
def end():
    """Digest of what the 08 program left: both exit records and its stop mark or deferral, whichever exist."""
    return sha(enc({str(p.relative_to(HOME).as_posix()):sha(read(p)) for p in (CODE/'EXIT',BASE/'EXIT',BASE/'HOLD',BASE/'DEFERRED') if has(p)}))
def status(g):
    read(CODE/'FILES',g['peer_package']);read(CODE/'grant.json',g['peer_grant'])
    need(not any(has(d/'COMMON_STOP') for d in (BASE,CODE)))
    if not has(CODE/'EXIT'):return 'waiting_08'
    if read(CODE/'EXIT')==b'0\n':
        need(read(BASE/'EXIT')==b'0\n' and not has(BASE/'HOLD'));closed(g)
        return 'released'
    if not has(D/'PEER_JUDGED'):return 'waiting_judgement'
    raw=read(D/'PEER_JUDGED');v=json.loads(raw)
    need(enc(v)==raw and set(v)=={'attempt','decision','end','ruling'} and v['attempt']=='ORDERCERT139_08')
    need(v['decision']=='OWN_FAILURE_08_ONLY' and v['end']==end() and re.fullmatch('[0-9a-f]{64}',v['ruling']))
    return 'judged'
