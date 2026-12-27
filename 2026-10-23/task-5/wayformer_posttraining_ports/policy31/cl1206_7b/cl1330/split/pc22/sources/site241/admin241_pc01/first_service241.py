"""PC-only integration candidate for an independently authenticated custodian.
No CLI, grant, constructor for the signed records, storage or child dispatch.
Parent owns the lock, evidence, quarantine, external accounting and actual exit.
"""
import os, stat
from pathlib import Path
ROOT=Path('/home/thsxw/wf_nuplan_7b_241_a01')
BATCH='wf-nuplan-7b-241-a01'
INDEX='383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'
SCOPE='88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031'
TIMING='2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51'
ENTRY='42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300'
HISTORY='e58857529294c29313c9ccf8844056dca235d3f9a399ec28afc0f490f13ccdcd'
ITEM13='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
ABSENCE='b289aa85936bd292e6926e789f284a1ce7aab60147f57d263877510050b6fe15'
def need(x):
    if not x:raise ValueError('241 HOLD')
def pin(h):
    need(type(h) is str and len(h)==64 and all(c in '0123456789abcdef' for c in h) and int(h,16))
    return h
def folder_id(p):
    s=p.lstat()
    need(stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700 and
         s.st_uid==1000090 and p.resolve(strict=True)==p)
    return dict(st_dev=s.st_dev,st_ino=s.st_ino)
def continuity(parent):
    # At passive placement and again at stage admission under the same trusted lock.
    # Custody directory metadata only. No list, file access or recursive validation.
    root=folder_id(ROOT)
    sub=folder_id(ROOT/'custody_before')
    need(root['st_dev']==sub['st_dev']==2065 and root!=sub)
    sealed=parent.verified_prior_custody(root=str(ROOT),batch_id=BATCH,attempt=1,
        host='newslab-server-241',index=INDEX,scope_sha=SCOPE,timing=TIMING,
        root_identity=root,custody_identity=sub,item13=ITEM13,root_check=ABSENCE)
    need(sealed.owner_decision==ITEM13 and sealed.root_absence_proof==ABSENCE)
    need(sealed.exit_code==0 and sealed.no_stop is True and sealed.exclusive_continuity is True
         and sealed.precheck_before_authorization is True and sealed.members==34)
    return {k:pin(getattr(sealed,k)) for k in ('root_absence_proof','custody_permit',
            'custody_spend','custody_seal','custody_completion','custody_exit','owner_decision')}

class First241:
    """Injected into frozen trust241.run_once only after parent checks, in a fresh child."""
    def __init__(self,parent):
        self.parent=parent
        self.state='fresh'
    def verified_first_for_this_process(self):
        prior_state=self.state
        self.state='hold'
        need(prior_state=='fresh')
        previous=continuity(self.parent)
        # Atomic across processes, including abandoned starts. The parent independently
        # verifies the grant, host, roles, own_base, fit chain, sealed versions, free
        # space/inodes, source tree, full inventory and time before consuming.
        ticket=self.parent.verify_and_consume_first(previous=previous,history=HISTORY,
            scope='Wayformer-nuPlan-7b',root=str(ROOT),batch_id=BATCH,attempt=1,
            item13=previous['owner_decision'],trusted_entry=ENTRY)
        self.spent=pin(ticket.consumption_sha256)
        g=dict(ticket.grant)
        need(g['phase'] in ('build','compare') and g['root']==str(ROOT) and g['truth_join'] is False)
        need(type(g['attempt']) is int and g['attempt']==1 and g['entry_sha256']==ENTRY)
        need(g['item13_sha256']==previous['owner_decision'])
        for k in ('inventory','permit','review_sha256','log_sha256'):pin(g[k])
        for k in ('s05_limit_bytes','required_free_bytes','required_inodes'):
            need(type(g[k]) is int and g[k]>0)
        if g['phase']=='build':
            need(ticket.build_done is None)
        else:
            need(pin(ticket.build_done)==g['build_done_sha256'])
        self.phase=g['phase']
        self.state='consumed'
        return g
    def commit_private(self,stage,access_sha,done_sha):
        prior_state=self.state
        self.state='hold'
        need(prior_state=='consumed')
        need(stage==self.phase)
        need(self.parent.retain_pending_once(phase=stage,consumption=self.spent,
             access=pin(access_sha),done=pin(done_sha)) is True)
        self.state='pending_exit'
