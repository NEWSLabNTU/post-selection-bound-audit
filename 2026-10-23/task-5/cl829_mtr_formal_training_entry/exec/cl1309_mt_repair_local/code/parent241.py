"""Static parent acceptance contract. No CLI, issuer, scheduler, server or default controller."""
from dataclasses import dataclass
from hashlib import sha256
import re
import history, calibration, origin241
from history import need

RUN='MT-CL1308-a02'
DEST='/home/thsxw/mtr_formal_241/mt_cl1308_a02'

@dataclass(frozen=True)
class Step:
    role:str
    seed:int
    inputs:tuple
    outputs:tuple
    config_sha:object
    order_sha:object
    membership_sha:str
    cpu_only:bool
    device:str

def schedule(bindings,roots,identity):
    pins,_,_=origin241.tables(bindings,roots,identity)
    yield Step('origin',0,('identity241','member_keys','three_configs','three_orders','snapshot_proofs'),
               ('private_index',),tuple(p['run_config_sha256'] for p in pins),tuple(p['order'] for p in pins),
               pins[0]['membership'],True,'cpu')
    for pin in pins:
        def spec(role,inputs,outputs):
            return Step(role,int(pin['seed']),inputs,outputs,pin['run_config_sha256'],pin['order'],
                        pin['membership'],role!='predict','241/GPU0' if role=='predict' else 'cpu')
        yield (spec('history',('private_index','history_snapshot','membership','config','order'),('pipe',)),
               spec('predict',('pipe','model40'),('private_predictions',)))
        yield spec('pair',('private_index','private_predictions','eligible_training_projection','membership',
                           'config','order'),('private_calibration',))

def prepare(bindings,roots,identity,package_digest):
    need(type(package_digest) is str and re.fullmatch('[0-9a-f]{64}',package_digest))
    return dict(run=RUN,host='241',root=DEST,package=package_digest,
                pins=tuple(sha256(b).hexdigest() for b in (bindings,roots,identity)),
                roles=tuple(schedule(bindings,roots,identity)),retry=False,cut_atol=0,value_atol=0)

class Broker:
    def __init__(self,private_site,index):
        self.require_training_role=private_site.require_training_role
        self.training_bytes=private_site.training_bytes
        self.training_snapshot=private_site.training_snapshot
        self.private_counts=private_site.private_counts
        self.identity_projection=index.identity_projection

class Pair:
    def __init__(self,private_site,index):
        self.require_training_role=private_site.require_training_role
        self.training_bytes=private_site.training_bytes
        self.training_snapshot=private_site.training_snapshot
        self.private_pair_counts=private_site.private_pair_counts
        self.closed_predictions=private_site.closed_predictions
        self.exclusive_residuals=private_site.exclusive_residuals
        self.approved_ego_index=index.approved_ego_index
        self.expected_ego_count=index.expected_ego_count
    @staticmethod
    def approved_numeric_tolerances(pin):
        return (0.,0.)

def private_stage(step,cap,modules,bindings,roots,identity):
    # Called only inside a dedicated principal. Nothing returned here is public.
    need(cap.authorized_exactly(RUN,'241',DEST,step) is True)
    jobs=tuple(schedule(bindings,roots,identity))
    need(step in tuple(z for j in jobs for z in (j if type(j) is tuple else (j,))))
    need(step.role!='origin')  # Only launch_cpu can dispatch the one origin.
    pin,_=history.plans(bindings,roots,step.seed)
    if step.role=='predict':
        return history.predict(cap,modules.train,bindings,roots,step.seed)
    index=origin241.LocalIndex(cap.verified_index(RUN,pin),bindings,roots,identity)
    if step.role=='history':
        records=history.project_history(Broker(cap,index),modules.train,bindings,roots,step.seed)
        n=0
        with cap.private_history_pipe(pin) as sink:
            for key,item in index.compare_history(pin,records):
                need(sink.append(key,item) is True)
                n+=1
            need(n==index.expected_ego_count(pin) and len(index.used)==100)
            return sink.finish(n)
    need(step.role=='pair' and cap.prediction_closed(pin) is True)
    return calibration.calibrate(Pair(cap,index),modules.train,modules.check_train,
                                 modules.K,modules.CB,bindings,roots,step.seed)

def administrative(step,receipt,n):
    # Build by inclusion, never relay a child payload, log or exception.
    need(type(receipt.exit_code) is int and receipt.exit_code==0)
    need(receipt.stage==step and receipt.closed is True and receipt.actual_exit_verified is True)
    need(type(receipt.sha256) is str and re.fullmatch('[a-f0-9]{64}',receipt.sha256))
    need(type(receipt.rows) is int and receipt.rows==n)
    return dict(run=RUN,host='241',role=step.role,seed=step.seed,exit=0,rows=n,
                receipt_sha256=receipt.sha256)

def accept(controller,bindings,roots,identity,package_digest):
    # Abstract required capabilities, never inferred from local metadata or a user flag.
    request=prepare(bindings,roots,identity,package_digest)
    need(controller.verify_independent_release(request) is True)
    with controller.resume_after_origin(request) as ticket:
        need(ticket.immutable_inputs_attested(request) is True)
        need(ticket.isolation_and_capacity_verified(request) is True)
        first=ticket.verified_closed_origin(request)
        n=first.rows
        need(type(n) is int and 0<n<=48379)
        out=[administrative(request['roles'][0],first,n)]
        for unit in request['roles'][1:]:
            stages=unit if type(unit) is tuple else (unit,)
            if len(stages)==2:
                # Queue outside pre-registration. Hold the real priority lease through both exits.
                with ticket.wait_for_gpu0_after_hp07_and_wfo(stages[1]) as lease:
                    need(lease.current() is True and ticket.gpu0_released_and_priority_clear(stages[1]) is True)
                    need(ticket.preauthorize_once(stages) is True)
                    reports=ticket.distinct_connected_workers(stages,private_stage)
            else:
                if stages[0].role=='pair':
                    need(ticket.confirm_closed_prediction(stages[0].seed) is True)
                need(ticket.preauthorize_once(stages) is True)
                reports=(ticket.isolated_worker(stages[0],private_stage),)
            need(len(stages)==len(reports) and ticket.reconcile(stages,reports) is True)
            for step,report in zip(stages,reports):
                out.append(administrative(step,report,n))
        need(len(out)==10 and ticket.finalize_private_once() is True)
        return tuple(out)
