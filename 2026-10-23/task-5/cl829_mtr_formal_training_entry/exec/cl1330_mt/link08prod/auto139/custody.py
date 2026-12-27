"""Authenticated original operator is the trust boundary, as in CL1311.
No signer creation, no private key, no login, no grant creation or launcher.
"""
import ctypes, os, time, socket, pwd
from . import handoff as h
from .gate_pc import CHAIN,RUN,digest,sha,canonical as enc,need
from .builder import run as NEXT
from .parent import BASE,RES,read,parse,private,reserve,clear

ROLES=('science07','common','facts06','resource')

def review(root):
    for name,pin in [('CHAIN_139_CL1311_r2_review2.md',h.REVIEW),
                     ('CLAIMS_CHAIN_139_CL1311_r2_review2.txt',h.CLAIMS),
                     ('DECISION_139_CL1311_r2.json',h.VERDICT)]:
        raw=read(root/name)
        need(sha(raw)==pin)
    need(raw==enc(dict(chain=CHAIN,decision='PASS',runs=[RUN,NEXT])))

def clearance(evidence,pins,msg):
    data=parse(evidence)
    trusted=parse(pins)
    challenge=parse(msg)
    need(set(data)==set(trusted)==set(ROLES))
    need(challenge['run']==RUN and challenge['next_run']==NEXT)
    for role in ROLES:
        need(digest(trusted[role]) and sha(enc(data[role]))==trusted[role])
    link=sha(msg)
    need(data['science07']==dict(challenge=link,run=RUN,review=challenge['review'],
         closed=challenge['closed'],science07='NOT_ACCEPTED'))
    facts=data['facts06']
    need(facts in [dict(chain=CHAIN,run=NEXT,common='UNRESOLVED',
               prior_closed=challenge['closed'],science06=v) for v in ('ACCEPTED','NOT_ACCEPTED')])
    need(data['common']==dict(challenge=link,run=NEXT,common='UNRESOLVED',
         science_sha=trusted['science07'],facts_sha=trusted['facts06']))
    grant=data['resource']
    lo,hi=grant['valid_from'],grant['valid_until']
    need(grant==dict(challenge=link,run=NEXT,common_sha=trusted['common'],
         resource='RESERVED_08',valid_from=lo,valid_until=hi,schedule=grant['schedule']))
    sched=grant['schedule']
    need(sched['from_ns']==lo*10**9 and sched['expires_ns']==hi*10**9)
    need(all(digest(sched[k]) for k in ('resource_proof','priority_proof')))
    need(sched['mode'] in ('shared','exclusive','group_idle'))
    if sched['mode']=='group_idle':
        need(sched['exclusive'] is False and sched.get('peak_proof') is None and sched['peak_mib'] is None and sched['margin_mib'] is None)
    else:need(digest(sched['peak_proof']))
    need(type(lo) is type(hi) is int and lo<=time.time()<hi)
    return dict(challenge=challenge,science07=data['science07']['science07'],facts=facts,
                resource=grant['resource'],valid_from=lo,valid_until=hi)

def receive(raw_records,*,delta,science_sha,common_sha,facts_sha,slot_sha):
    """Only the original authenticated operator may invoke after the real review.
    Four external pins must come from verified handoffs independent of these bytes.
    This function has no authority to decide or collect anything.
    """
    need(socket.gethostname()=='newslab-server139')
    need(os.getuid()==os.geteuid()==pwd.getpwnam('thsxw').pw_uid)
    private(BASE);private(RES);clear()
    need(parse(read(RES/'transfer'))['delta']==delta)
    msg=read(RES/'challenge')
    need(parse(msg)['delta']==delta)
    need(set(raw_records)==set(ROLES))
    pins=enc(dict(science07=science_sha,common=common_sha,facts06=facts_sha,resource=slot_sha))
    evidence=enc({k:parse(raw_records[k]) for k in ROLES})
    try:
        clearance(evidence,pins,msg)
        reserve('approval.pins',pins)
        reserve('approved.pending',evidence)
        clear()
        # Linux renameat2(RENAME_NOREPLACE), same private filesystem, atomic MOVED_TO.
        libc=ctypes.CDLL(None,use_errno=True)
        need(libc.renameat2(-100,os.fsencode(RES/'approved.pending'),
                            -100,os.fsencode(BASE/'clearance.json'),1)==0)
        h.syncdir(BASE); h.syncdir(RES)
    except BaseException:
        reserve('HOLD',enc(dict(phase='authorization',time=h.now())))
        raise
    return sha(evidence)
