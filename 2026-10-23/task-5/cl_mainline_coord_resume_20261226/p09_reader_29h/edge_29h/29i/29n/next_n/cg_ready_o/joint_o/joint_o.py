"""Private CG development junction. Only the original 142 launcher calls fit_one.
No source discovery, substitute supplier, test data, grant or command entry.
"""
from copy import deepcopy
import os
from pathlib import Path

import cg_supervisor_o as sup
import launch_ready as launch
from reader_ready import DevelopmentCursor

need = sup.need
ROOT = Path('/home/thsxw/wf_cg_dev_29o_a01')


def _check_roots(plan):
    if plan.profile == 'BOUND_DEV':
        need(plan.admin.checked()==ROOT/'admin' and plan.private.checked()==ROOT/'private',
             'installation roots')


class _Port:
    """Delegate all operator operations. Only intercept stage and close evidence."""
    def __init__(self, plan, ticket, holder, authorize, independent):
        self.plan, self.t, self.holder = plan, ticket, holder
        self.authorize, self.independent = authorize, independent
        self.cursor = self.audit = None

    def __getattr__(self, name):
        return getattr(self.holder,name)

    def permit(self, stage):
        need(self.authorize(self.t.seed,self.t.expected_sha256,stage) is True,'inactive')

    def confirm(self, phase, envelope):
        if phase == 'RESERVED_BEFORE_DEV':
            self.permit('open')
            sup._mark(self.plan,self.t.seed,'opening',sup._scope(self.plan,self.t))
        if phase == 'FETCH':
            self.permit('fetch')
        return self.holder.confirm(phase,envelope)

    def close_receipt(self,seed,binding_sha256,opens,hashes,attempts,lookups):
        c = self.cursor
        need(c is not None and c.closed and c.stream.closed and self.audit is None,
             'premature close')
        need((seed,binding_sha256)==(self.t.seed,self.t.expected_sha256)
             and (opens,hashes,attempts,lookups)==(1,1,len(c.keys),len(c.keys)),
             'cursor coverage')
        need(self.holder.close_receipt(seed,binding_sha256,opens,hashes,attempts,lookups)
             is True,'operator coverage')
        self.permit('audit')
        record = self.independent(seed,binding_sha256)
        expected = dict(seed=seed,binding_sha256=binding_sha256,activations=1,h5_checks=1,
                        fetches=lookups,unique=len(set(c.keys)),closed=True,
                        keys_sha256=sup.digest(sup.wire(c.keys)))
        need(type(record) is dict and sup.wire(record)==sup.wire(dict(
            expected,attempts=attempts,lookups=lookups,generation=c.generation)),
            'independent access')
        sup._mark(self.plan,seed,'access',expected)
        self.audit = expected
        return True


def _member(plan,seed,*,engine,binding_bytes,port,authorize,audit_source,seal,prepare):
    _check_roots(plan)
    t = sup._plan(plan,seed)
    scope = sup._scope(plan,t)
    need(sup._record(plan,seed,'slot')==scope,'slot')
    pid = os.getpid()
    sup._mark(plan,seed,'consumed',dict(scope=scope,pid=pid))
    sup._previous(plan,seed)
    checked = _Port(plan,t,port,authorize,audit_source)
    checked.permit('fit')
    p = prepare(engine=engine,seed=seed,expected_sha256=t.expected_sha256,
                binding_bytes=binding_bytes,port=checked)
    c = p.source
    try:
        need(type(p) is launch.Prepared and p.engine is engine and p.seed==seed
             and p.expected_sha256==t.expected_sha256 and p.binding_bytes==binding_bytes
             and type(c) is DevelopmentCursor and c.port is checked and c.check is p.check
             and c.seed==seed and c.binding_sha256==t.expected_sha256,'prepared identity')
        binding,keys,_ = sup._preflight(plan,t,engine,p.binding_bytes,p.rows)
        need(keys==c.keys,'prepared order')
        checked.cursor = c
        readback = None

        def put_and_readback(raw):
            nonlocal readback
            need(checked.audit is not None and c.closed and c.finished and not c.invalid
                 and readback is None and type(raw) is bytes and raw,'private write')
            checked.permit('put')
            name = str(seed)+'.cg-dev'
            sup._once(plan.private,name,raw)
            actual = sup._exact(plan.private,name,raw)
            readback = sup.digest(actual)
            return actual

        cohort = engine.Cohort(profile=plan.profile,program=sup.PROGRAM,runtime=plan.runtime)
        result = launch.run_one(cohort=cohort,prepared=p,put_and_readback=put_and_readback)
        need(sup.valid_hash(readback) and result==dict(seed=seed,
             binding_sha256=t.expected_sha256,output_sha256=readback,windows=len(keys),
             status='FIT_RETURNED',profile=plan.profile),'worker result')
        receipt = dict(scope=scope,pid=pid,days=binding['days'],common=binding['common'],
                       system=binding['system'],audit=checked.audit,output_sha256=readback)
        checked.permit('seal')
        need(seal(deepcopy(receipt)) is True,'seal')
        sup._mark(plan,seed,'sealed',receipt)
    except BaseException:
        # run_one already aborts on its own exceptions. Cover failures before entry.
        if not c.closed:
            c.abort()
        raise


def worker_exit(plan,seed,*,engine,binding_bytes,original_code,review_bytes,port,
                authorize,audit_source,seal):
    """Only the original production prepare with its own station guard."""
    try:
        need(plan.profile=='BOUND_DEV','profile')

        def original(**kw):
            return launch.prepare(original_code=original_code,review_bytes=review_bytes,**kw)

        _member(plan,seed,engine=engine,binding_bytes=binding_bytes,port=port,
                authorize=authorize,audit_source=audit_source,seal=seal,prepare=original)
    except BaseException:
        raise SystemExit(1) from None


def supervise(plan,seed,*,authorize,launch,confirm_seal,reconcile,archive):
    """Independent protected parent. No private values are in the success projection."""
    _check_roots(plan)

    def account(receipt):
        need(reconcile(deepcopy(receipt)) is True,'accounts')
        expected = sup.digest(sup.wire(receipt))
        archived = archive(deepcopy(receipt))
        need(type(archived) is str and archived==expected,'archive')
        sup._mark(plan,seed,'archive',dict(scope=receipt['scope'],receipt=archived))
        return True

    sup._plan(plan,seed)
    for prior in plan.tickets[:sup.SEEDS.index(seed)]:
        accepted = sup._record(plan,prior.seed,'sealed')
        accepted['exit'] = 0
        need(sup._record(plan,prior.seed,'archive')==dict(
            scope=sup._scope(plan,prior),receipt=sup.digest(sup.wire(accepted))),
            'prior archive')
    return sup.supervise(plan,seed,authorize=authorize,launch=launch,
                         confirm_seal=confirm_seal,reconcile=account)
