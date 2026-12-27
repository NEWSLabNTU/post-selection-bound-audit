"""Read only S08 supervisor receipts. No access to its ledger or process."""
import os,json
from supervisor import need,sha,read,HOME
BASE=HOME/'MT_CL1330_ORDER_HIGH_S08_08'
CODE=BASE.with_name(BASE.name+'_code')
PKG='706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55'
GRANT='0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb'
def has(p):return os.path.lexists(p)
def arm(role):
    base=BASE/role
    start=read(base/'START')
    u=json.loads(start)
    need(u['grant']==GRANT and u['seed']=='08' and u['role']==role)
    closed=json.loads(read(base/'CLOSED'))
    need(closed['start']==sha(start) and closed['role']==role and closed['release'] is False)
    need(closed['stages']==[json.loads(read(base/(x+'.exit'))) for x in ('produce','verify')])
    need([x['rc'] for x in closed['stages']]==[0,0])
    need(closed['totals']['windows']==5858 and closed['totals']['actions']==148468)
    return closed
def status():
    read(CODE/'FILES',PKG);read(CODE/'grant.json',GRANT)
    for d in (BASE,CODE):
        need(not any(has(d/n) for n in ('COMMON_STOP','HOLD','DEFERRED')))
    for d in (BASE,CODE):
        if has(d/'EXIT'):need(read(d/'EXIT')==b'0\n')
    if has(CODE/'EXIT'):
        need(read(BASE/'EXIT')==b'0\n')
        pair=json.loads(read(BASE/'CLOSED'))
        need(pair==dict(grant=GRANT,seed='08',release=False,arms={k:arm(k) for k in ('formal','certificate')}))
        return 'released'
    if has(BASE/'EXIT') or has(BASE/'CLOSED') or has(BASE/'certificate'):return 'wait'
    if has(BASE/'formal/CLOSED'):
        arm('formal')
        return 'between'
    return 'wait'
def eligible(g,phase):
    mode=status()
    return (mode=='released' and phase=='returned') or (g['during_c'] and mode=='between' and phase=='active')
