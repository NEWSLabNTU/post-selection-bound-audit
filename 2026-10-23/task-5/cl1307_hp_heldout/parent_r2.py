"""HP07-a01 in-domain parent adapter. No standalone entry, grant creation or test mode.
The site controller must attest the entire import tree before importing this module.
"""
from contextlib import contextmanager
from types import SimpleNamespace, MappingProxyType as frozen
import numpy as np
from cl1306_keyan10.auto.core import interface, reducer, runner, transport
from cl1306_keyan10.auto.core.bounds import SEEDS
from cl1306_keyan10.auto.core.pair import need
from cl1307_hp_combo import combo
from cl1307_keyan10.hp.join import Origin
from cl1307_keyan10.hp.ledger import pin as counter_pin
from cl1307_keyan10.hp.receipt import Restricted
from . import sources, weights
from .sources import RUN, SCOPE, COUNT, digest
from .pins import CORE, DEPS, PINS

COMBO = frozen({'combo.py':'02987c6fbfd0793ff9790dcb74962af85e7d5c4adbb2afd651b53b2ec519b734',
                'origin_r5.py':'02e53659a509ebd05b7b59733b3b9793c204cf810ce3bd70e0229ac3844cf97a'})


def modules(site):
    loaded = site.verified_modules(CORE,DEPS,COMBO)
    m = combo.bind_modules(loaded)
    m.COM,m.CB = loaded['cl131.common'],loaded['cl131.cache_build']
    m.FV,m.LH = loaded['cl162.features_v1'],loaded['load_heldout']
    m.MA = loaded['cl131.model_adapter']
    need(m.LED.CB is m.CB and m.COM.AGENT_FIELDS==m.LED.AGENT_FIELDS)
    need(m.MA.top1 is m.LED.top1 and m.COM.K==m.FV.K==14)
    return m


def pin_scope(site, seed):
    pin = site.approved_input_pins(seed)
    need(type(pin) is combo.Pin and pin.seed==seed and pin.grant==site.grant)
    need(pin==counter_pin(seed))
    p = PINS[seed]
    need(pin.a1_sha256==p['a1'] and pin.checkpoint_sha256==p['checkpoint_sha256'])
    need(pin.config_fingerprint==p['config'])
    return pin


def project_seed(source,m,io1,seed,ws):
    rows,header = sources.ledger_index(m,io1,seed,ws)
    singles = [sources.single(m,io1,seed,w,rows[w.key]) for w in ws]
    s,n6 = sources.decisions(io1,seed,rows,ws)
    for i,(h,_) in enumerate(singles):
        if s['acted'][i]:
            need(h['a_type'][s['ungated_row'][i]]==m.C.A_REP)
    a,cols,fit_cols = sources.coefficients(m,io1,seed)
    projected,checks,companions = source.attach(seed,m,ws,singles,(s,n6),PINS[seed]['a1'])
    need(len(checks)==len(projected)==COUNT)
    for i,w in enumerate(projected):
        # Parent hashes the original final predictions independently of CPU reconstruction.
        final = w.hist['final']
        ref = {'N6':n6['output'][i],'S':s['output'][i],**{k:w.hist['output_%d'%k] for k in (2,3,5)}}
        encoded = transport.encode(ref)
        need(encoded==transport.encode(final) and digest(encoded)==checks[w.key])
    return (SimpleNamespace(windows=tuple(projected),coefficients=a,f0_columns=cols,
              bound_f0_columns=fit_cols,authorised_roster=list(source.inputs.roster),
              anchor_speed=frozen({w.key:w.speed for w in ws}),grant=source.inputs.pins[seed].grant,
              header=header,companions=frozen(companions),pin=source.inputs.pins[seed]), frozen(checks))


class Guard:
    """Bound only inside a fresh authenticated seed process, with a single projection."""
    def __init__(self,site,seed):
        self.site,self.seed = site,seed
        self.taken = self.used = self.barrier = self.leased = False

    @contextmanager
    def take_one_projection(self,seed):
        need(seed==self.seed and not self.taken)
        self.taken = True
        with self.site.take_isolated_projection(RUN,seed) as pack:
            need(pack.pin==pin_scope(self.site,seed) and pack.grant==self.site.grant)
            need(all(w.system==seed for w in pack.windows))
            self.pack = pack
            pack.modules = modules(self.site)
            pack.validate_bytes_and_model_pins = self.validate
            # No index is created during H. Install the actual reducer after the lease.
            yield pack
        self.pack = None

    def validate(self):
        p = self.pack
        for w in p.windows:
            for a in (*w.cache.values(),*w.single.values()):
                need(type(a) is np.ndarray and not a.flags.writeable)
        need(all(not a.flags.writeable for a in p.coefficients.values()))
        return self.site.verify_private_projection(self.seed,p)

    def report_cpu_match_and_block(self,seed,rows,historical):
        need(seed==self.seed and self.taken and not self.barrier)
        self.site.report_cpu_match_and_block(seed,rows,historical)
        self.barrier = True

    def verify_barrier_and_device_lease(self,seed,grant):
        need(self.barrier and not self.leased and seed==self.seed and grant==self.site.grant)
        need(self.site.verify_barrier_and_device_lease(seed,grant) is True)
        self.leased = True
        pack = self.pack
        dest = Restricted(self.site.exclusive_index_directory(seed),seed,grant,pack.windows,pack.companions)
        pack.private_reducer = reducer.Reducer(seed,pack.authorised_roster,dest)
        return True

    @contextmanager
    def checked_model(self,seed):
        need(seed==self.seed and self.leased and not self.used)
        self.used = True
        p = self.pack
        ad = weights.load(self.site,p.modules,p.pin,p.header)
        yield ad
        need(self.site.record_model_completion(seed,ad.identity,ad.calls,ad.items) is True)

    def attest_runtime(self,seed,ad):
        return self.site.attest_runtime(seed,ad)

    def verify_frozen_runtime(self,seed,ad):
        return self.site.verify_frozen_runtime(seed,ad)

    def seal_child_summary(self,seed,terminal,expected,private_reducer):
        need(private_reducer is self.pack.private_reducer and private_reducer.dest.done)
        self.site.seal_child_summary(seed,terminal,expected,private_reducer)


def isolated_child(site,seed,sock):
    need(seed in SEEDS and site.confirm_isolated_cpu_child(RUN,seed,sock) is True)
    runner.child(Guard(site,seed),seed,sock)


class Run:
    """Delegate process, receipt, resource and barrier operations to the real supervisor."""
    def __init__(self,site):
        self.site = site
        need(site.run_id==RUN and site.scope==SCOPE)
        need(site.owner_grant_and_counter_committed() is True and site.quarantine_ready() is True)
        need(site.pair_and_history_admitted(RUN,SEEDS) is True)
        need(site.supervised_parent_tree_pinned() is True and site.evaluate_or_reopen_enabled() is False)
        need(site.cache_writers_excluded_for_lifetime() is True and site.cpu_memory_budget_proven() is True)
        need(site.isolation_and_restricted_exit_proven() is True)
        need(site.bind_sources_without_reopen() is True)
        self.m = modules(site)
        self.pins = {s:pin_scope(site,s) for s in SEEDS}
        self.io1 = sources.Once(site,self.m.COM,'H')
        self.ws,self.triple = sources.shared(self.m,self.io1)
        self.checks = {}
        self.source = None

    def __getattr__(self,key):
        return getattr(self.site,key)

    def primary_roster(self):
        return self.triple[1]

    def independent_roster(self):
        return tuple(r[:3] for r in self.triple[2])

    def verified_three_roster_sources(self):
        return self.triple

    def bind_sources_without_reopen(self):
        return self.site.same_bound_sources(self.grant)

    def approved_input_pins(self,seed):
        return self.pins[seed]

    def h_checks(self,seed):
        return self.checks[seed]

    def start_cpu_only(self,child,seed,remote,project):
        need(child is runner.child and project is interface.project and seed not in self.checks)
        need(seed==SEEDS[len(self.checks)])
        if self.source is None:
            self.source = Origin(self.site,self.m.COM,self.grant,self.primary_roster(),self.pins)
        pack,checks = project_seed(self.source,self.m,self.io1,seed,self.ws)
        self.checks[seed] = checks
        return self.site.start_projected_cpu(isolated_child,seed,remote,pack)


class Authority:
    def __init__(self,control):
        self.control = control

    @contextmanager
    def consumed_scope(self,scope):
        need(scope==SCOPE)
        with self.control.consumed_scope(scope) as site:
            run = Run(site)
            yield run
            need(set(run.checks)==set(SEEDS)==run.source.inputs.taken and not run.source.inputs.failed)
            need(site.close_projection_lifetime(RUN) is True)


def execute(control):
    """Called once by the signed supervisor. No direct path, token or CLI overrides."""
    runner.execute(Authority(control))
