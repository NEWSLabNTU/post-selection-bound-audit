"""Candidate inside the existing WF custodians. No paths opened, no authorization issued.
External trusted bootstraps own signed grant authentication, atomic spend, failure locks,
confidential endpoints and audited custody. These objects are scoped to one invocation.
"""
from hashlib import sha256
from types import SimpleNamespace
from functools import wraps
import re


def require(ok):
    if not ok:
        raise ValueError('WF custody refused')


def digest(data):
    require(type(data) is bytes)
    return sha256(data).hexdigest()


def pin(v):
    require(type(v) is str and re.fullmatch('[0-9a-f]{64}',v) and int(v,16))
    return v


def transition(method):
    """Any failure makes the local instance unusable, even after a caught exception."""
    @wraps(method)
    def call(self,*args,**kw):
        require(not self.stopped)
        self.stopped=True
        value=method(self,*args,**kw)
        self.stopped=False
        return value
    return call


class Apply241:
    """Supply to first22_r3 apply_session.once_from_verified_bootstrap.
    The authority and independent confirmer are injected by the trusted outer service.
    They must enforce durable state across processes. No client-supplied proofs.
    """
    def __init__(self,authority,confirmer,archive22,desk):
        require(authority is not confirmer and digest(desk)==archive22.PIN)
        self.authority,self.confirmer=authority,confirmer
        self.archive,self.desk=archive22,desk
        self.stopped=False
        self.grant=self.receipt=None
        self.public=self.taken=0
        self.staging=False

    @transition
    def verified_grant_for_this_process(self):
        require(self.grant is None)
        g=self.authority.verified_grant_for_this_process()
        self.grant=(pin(g.inventory),pin(g.permit),pin(g.item13_sha256))
        return g

    @transition
    def verify_and_consume(self,**pins):
        require(self.grant is not None and self.receipt is None)
        require((pins['inventory'],pins['permit'],pins['item13'])==self.grant)
        require(pins['host']=='newslab-server-241' and pins['scope']=='Wayformer-nuPlan-7b'
                and pins['phase']=='apply' and type(pins['attempt']) is int and pins['attempt']==1)
        result=self.authority.verify_and_consume(**pins)
        require(result.consumed_for==pins)
        self.receipt=pin(result.durable_receipt_sha256)
        return result

    @transition
    def verified_first_success(self,**query):
        seeds=self.archive.SEEDS
        require(self.receipt and self.public<len(seeds) and query['system']==seeds[self.public])
        require(query['grant_receipt']==self.receipt)
        evidence=self.confirmer.authenticated_evidence(**query)
        require(self.archive.matches(self.desk,query=query,verified_token=self.receipt,
            verified_item13=self.grant[2],authenticated_evidence=evidence) is True)
        witness=self.authority.verified_first_success(**query)
        require(witness.locked_and_archived_for==query)
        raw=witness.public_bytes
        require(digest(raw)==query['receipt'])
        self.public+=1
        def take_handoff_once(**match):
            return self._take(query,witness,match)
        return SimpleNamespace(locked_and_archived_for=dict(query),public_bytes=raw,
                               take_handoff_once=take_handoff_once)

    @transition
    def open_private_staging(self,token,binding):
        require(self.public==len(self.archive.SEEDS) and self.receipt==token and not self.staging)
        out=self.authority.open_private_staging(token,binding)
        self.staging=True
        return out

    @transition
    def _take(self,query,witness,match):
        seeds=self.archive.SEEDS
        require(self.staging and self.taken<len(seeds) and query['system']==seeds[self.taken])
        require(match==query and witness.locked_and_archived_for==query)
        self.taken+=1
        raw=witness.take_handoff_once(**query)
        require(digest(raw)==query['handoff'])
        return raw


TRAIN_PATH='/mnt/disk1/thsxw/cl417_exposure/p1/work/train_pool_v2_recordings.csv'


class DateSide:
    """Run only at the named registry holder or inside 241. No PC date transport.
    The receiver also accepts an existing projection after external source authentication.
    """
    def __init__(self,service,source13):
        self.s,self.src=service,source13
        self.stopped=self.used=False

    def _start(self,host):
        require(not self.used)
        self.used=True
        g=self.s.verified_grant_for_this_process()
        require(g.host==host and g.sender==243 and g.receiver==241 and g.truth_join is False)
        require(g.source_sha256==self.src.TRAIN and g.source_path==TRAIN_PATH)
        pin(g.item13_sha256)
        return g

    @transition
    def export243(self):
        g=self._start(243)
        projected=self.src.project_training(self.s.take_registry_once(g))
        # The private sender authenticates the projection and transmits it only to 241.
        h=digest(projected)
        require(self.s.send_verified_dates(g,projected,h) is True)
        return h

    @transition
    def seal241(self,roster,exposure_bytes,connected_blocks):
        g=self._start(241)
        # Independently authenticated before accepting the private message.
        proof=self.s.authenticated_projection(g)
        require(proof.source_sha256==self.src.TRAIN and proof.item13_sha256==g.item13_sha256)
        h=pin(proof.projection_sha256)
        raw=self.s.receive_verified_dates_once(g,proof)
        require(digest(raw)==h)
        nodes=self.src.bind(roster,exposure_bytes,raw,roster_sha256=pin(g.roster_sha256),
                            training_projection_sha256=h)
        status=self.src.graph_status(nodes,connected_blocks)
        require(self.s.commit_private(g,proof,nodes,status) is True)
        return status['projection_sha256']


def relay_stage(custodian,relay30,stage):
    """One stage in a dedicated process. Only approved SSH handles can reach relay30.once.
    The original holder owns exclusive admission and authenticated predecessor receipts.
    """
    require(stage in relay30.STAGES)
    with custodian.consume_once(stage) as live:
        s=relay30.validate(live.spec)
        require(s['stage']==stage and live.item13_sha256==s['item13_sha256']
                and live.inventory_sha256==s['inventory_sha256'])
        require(live.truth_join is False)
        expected=relay30.STAGES[:relay30.STAGES.index(stage)]
        require(tuple(r['stage'] for r in live.reconciled)==expected)
        sessions=set()
        for past in live.reconciled:
            require(past['item13_sha256']==s['item13_sha256'] and
                    past['inventory_sha256']==s['inventory_sha256'])
            sessions.add(pin(past['session']))
        require(len(sessions)==len(expected))
        session=pin(live.pair_sha256)
        require(session not in sessions and session==relay30.pair_sha(s,live.public241,live.public142))
        grants=live.permit_pins
        require(set(grants)=={'241','142'} and pin(grants['241'])!=pin(grants['142']))
        if stage=='project':
            require(live.prior_pins is None)
        else:
            p=live.prior_pins
            require(set(p)=={'permit','access','done'} and pin(p['permit']) not in grants.values())
            require(pin(p['access']) and pin(p['done'])==live.forward_done_sha256
                    and live.forward_exit==0 and live.no_stop is True)
        jobs,argv_sha=live.approved_binary_handles()
        pc=relay30.once(s,live.public241,live.public142,session,jobs,argv_sha)
        src,dst=(live.authenticated_closure(h) for h in (s['sender'],s['receiver']))
        require(relay30.reconcile(s,live.public241,live.public142,session,pc,src,dst) is True)
        require(live.commit_and_readback(pc,src,dst) is True)
    return session
