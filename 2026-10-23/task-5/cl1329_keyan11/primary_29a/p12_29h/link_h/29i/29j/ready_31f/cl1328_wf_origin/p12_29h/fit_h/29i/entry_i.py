"""Bind a current, independently verified original-domain release to one worker.
Only a live trusted caller may supply take_verified. Never parse a user-supplied
file as authority. No local issuance, proof generation, fallback or command line.
"""
from importlib import import_module

from . import custody_i as c
from .port_i import AttachedFit
from ... import wire29h as w

_acts = import_module('.29k.sealed_k_acts', __package__)


class Keeper:
    """Input: a consuming zero-argument function from the original process owner.
    It authenticates this worker and the approved execution, blocks network and
    unapproved inputs, and returns an already verified mapping for this process.
    complete_no_label is scoped to entire objects, including unselected members.
    Descendant proofs cover only the hashes selected by the authorized readers
    along exactly the declared manifest/index ancestry.
    """
    def __init__(self, take_verified):
        self._take = take_verified
        self._approved = None
        self._used = set()

    def take_scope(self, scope, pid, exe, lock, manifest, build, roles):
        take, self._take = self._take, None
        w.need(callable(take) and self._approved is None, 'WF_HANDOVER')
        release = take()
        w.exact(release, 'scope pid executable lock manifest build complete_no_label', 'WF_DECISION')
        w.need(type(release['pid']) is int and (release['scope'], release['pid'], release['executable'],
               release['lock'], release['manifest'], release['build']) ==
               (scope, pid, exe, lock, manifest, build) and scope == c.SCOPE
               and lock == w.CODE_LOCK and manifest == c.R['manifest_pin'] and build == c.R['build'],
               'WF_CURRENT')
        whole = release['complete_no_label']
        w.need(type(whole) is dict and roles == c.ROLES and set(whole) == set(roles), 'WF_SCOPE_ROLES')
        src, pins = c.R['code'], c.R['pins']
        # These are identities, never evidence of label freedom by themselves.
        # The independent release must have attested exactly these complete chains.
        history = (pins['cache'], src['history'], src['storage'])
        ledger = (pins['F'], pins['cache'], src['ledger'], src['storage'], src['adapter'])
        expected = {'stage': (pins['stage'],build), 'excluded': (pins['excluded'],build),
                    'configuration': (pins['F'],manifest), 'history-index': history, 'history': history,
                    'ledger-header': ledger, 'ledger-index': ledger, 'trajectory': ledger}
        w.need(whole == expected, 'WF_SCOPE_SOURCE')
        self._approved = frozenset(whole)
        return True

    def prove_whole(self, scope, role, name, h, path):
        w.need(self._approved is not None and scope == c.SCOPE and role in self._approved
               and name not in self._used and w.pin(h), 'WF_ROLE')
        fixed = c.R['fixed']
        if role in ('stage','excluded','configuration','history-index'):
            key, label = {'stage':('stage','stage'), 'excluded':('excluded','excluded'),
                          'configuration':('F','F.json'), 'history-index':('cache','cache/INDEX.json')}[role]
            w.need((name,h,path) == (label,c.R['pins'][key],fixed[key]), 'WF_FIXED')
        elif role == 'history':
            w.need(name.startswith('cache/') and name.endswith('.npz') and w.pin(name[6:-4])
                   and path == fixed['cache'].rsplit('/',1)[0] + '/' + name[6:], 'WF_HISTORY_PATH')
        else:
            parts = name.split('/')
            w.need(len(parts)==3 and parts[0] in w.SEEDS and parts[1]=='ledger', 'WF_LEDGER_ID')
            seed, _, leaf = parts
            if role == 'trajectory':
                w.need(leaf.endswith('.npz') and w.pin(leaf[:-4]), 'WF_TRAJECTORY')
            else:
                allowed = {'ledger-header':'HEADER.json','ledger-index':'INDEX.json'}
                w.need(leaf == allowed[role], 'WF_LEDGER_LEAF')
            w.need(path == c.R['roots'][seed]+'/'+leaf, 'WF_LEDGER_PATH')
        self._used.add(name)
        return True


class Inputs:
    """One cell. Supply the original generator, combiner and paired downstream.
    The combiner can call inputs.fit.current(outer) during its live fold only.
    """
    def __init__(self, take_verified):
        self.view = c.Origin(Keeper(take_verified))
        self.fit = AttachedFit()

    def run(self, common, generate, combiner, downstream, report):
        # common.four starts its meter BEFORE read_cell. No duplicate projection.
        return common.four(self.view.read_cell, self.view, generate, self.fit,
                           combiner, downstream, report)


def wayformer_31f(measured_next, *, keeper, wf_site_l, first_buffers, bank, ids, eng,
                  root, name, bind, pair_store, bound, reduced, wf_history=None):
    """Run inside the admitted holder. All inputs and the destination belong to it.

    Preload wayformer_sources and the original Cursor and writer modules before
    intake. Supply the holder's scoped keeper, authenticated first-read bytes
    by tag, one aligned immutable mm bank and the shared draw and engine objects.
    Optional history must already be authenticated for this scope.
    """
    wf = measured_next.wayformer_sources()
    w.need(type(keeper) is MechanismKeeper and _acts.Origin is wf.Origin,
           'WF_SECOND_USE_KEEPER')
    tags = measured_next.c.TAGS
    w.need(set(first_buffers) == set(tags), 'WF_FIRST_TAGS')
    cursors = {t: wf_site_l.Cursor(first_buffers[t]) for t in tags}
    data, origin, _ = measured_next.only_once(wf.Origin(keeper))()
    cell = measured_next.link.project(data)
    del data
    measured_next.link.bind_view(cell, origin)
    w.need(tuple(item[1] for item in bank) == origin.pins, 'WF_BANK_ANCHORS')
    prepared = wf.prep.prepare(cell, bank)
    out, reports = measured_next.mechanism(prepared, ids, cursors, origin, eng,
                                           wf_history=wf_history)
    wf.writer.write(root, name, out, bind, measured_next=measured_next,
                    pair_store=pair_store, bound=bound, reduced=reduced)
    return reports


class MechanismKeeper:
    """Ledger input for run_owner. The live grant and its independent binding
    come from the admitting process. Neither authorizes opening a target here.
    """
    take = _acts.Keeper.take

    def __init__(self, take_verified, *, approved_scope, approved_release):
        w.need(w.uid(approved_scope) and approved_scope not in (c.SCOPE, _acts.PURPOSE)
               and w.pin(approved_release), 'WF_SECOND_USE_BINDING')
        self._take = take_verified
        self._expected = approved_scope, approved_release

    def begin(self):
        consume, self._take = self._take, None
        w.need(callable(consume), 'WF_HANDOVER')
        k = _acts
        w.need(k.c is c and k.w is w, 'WF_SOURCE_PACKAGE')
        pid, exe = c.process()
        current = consume()
        w.exact(current, 'scope pid executable lock manifest build complete_no_label journal release',
                'WF_DECISION')
        w.need(c.process() == (pid, exe) and type(current['pid']) is int
               and w.uid(current['scope']) and w.pin(current['release'])
               and (current['scope'], current['release']) == self._expected
               and (current['pid'], current['executable'], current['lock'],
                    current['manifest'], current['build']) ==
                   (pid, exe, w.CODE_LOCK, k.R['manifest_pin'], k.R['build']), 'WF_CURRENT')
        w.need(type(current['complete_no_label']) is dict
               and current['complete_no_label'] == k.policy()
               and callable(current['journal']), 'WF_SCOPE_SOURCE')
        self.used = set()
        self.journal = current['journal']
        self.code, self.refs = k.verified_software(self.take)
        self.binding = c.identities(*(self.take(role, k.R['fixed'][role], k.R['pins'][role])
                                      for role in k.ROOTS[:2]))
        return self.binding
