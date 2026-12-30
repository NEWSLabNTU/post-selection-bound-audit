"""Local A23 extension for the original authenticated process, without an installed binding.

Before verified module load, that process alone supplies three immutable tuples
under __a23_verified_context__. No CLI, runtime setter, default permit or service.
The coordinator confirms one public fixed order and the loader/version measurements.
The custodian independently binds its one retained parent object and one component.
The original process measures what it actually loaded, retaining the ancestor handle.
The tuples can convey evidence only across that trusted in-process boundary. They
cannot authenticate themselves or turn this source into an authority.
"""
from contextlib import ExitStack
from hashlib import sha256
import json
import os
from pathlib import PureWindowsPath
import re
import sys
import threading
import time
from types import SimpleNamespace

_LOAD = globals().get('__a23_verified_context__')
_LOCK = threading.Lock()
_TAKEN = False
_DIRECT = '2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273'
_SUPPORT = 'affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c'
_SUPERVISOR = '990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703'
_PARENT = '57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070'
_HANDLES = '83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a'
_DIRECTIVE = 'fb7ba3bac196d94d2acd010229331db4dd71a3f8ff9b8b17236b5aecb3f12059'
_VERDICT = 'RESTRICTED_WIRE_ONLY'


def _need(ok):
    if not ok:
        raise PermissionError('HOLD')


def _sha(data):
    _need(type(data) is bytes)
    return sha256(data).hexdigest()


def _pin(s):
    return type(s) is str and re.fullmatch('[0-9a-f]{64}', s) and len(set(s)) > 1


def _identity(key):
    _need(type(key) is tuple and len(key) == 3 and
          all(type(i) is int and 0 <= i < 2**32 for i in key) and any(key[1:]))
    return key


def _join(coordinator, entrusted, measured, decision, custody, offered, now):
    # The two independent seals identify the ONLY allowed source of expectations.
    # No operating system object is touched during this stage.
    _need(all(type(v) is tuple for v in (coordinator, entrusted, measured)))
    order, instance, number, once, fixed, code, loader, runtime = coordinator
    grant, order_ref, tx, basis, anchor, leaf, first, last = entrusted
    code_now, loader_now, runtime_now = measured
    pins = (order, grant, once, fixed, code, loader, runtime, basis)
    _need(all(map(_pin, pins)) and len(set(pins)) == len(pins))
    _need(type(number) is int and number == 1 and instance == 'WF241_EXISTING_AM28_C')
    _need((order_ref, tx) == (order, once))
    _need((code, loader, runtime) == (code_now, loader_now, runtime_now))
    _need(type(first) is type(now) is type(last) is int and 0 < first <= now < last)
    _identity(anchor)
    _need(type(leaf) is str and re.fullmatch('[A-Za-z0-9_][A-Za-z0-9_.-]{0,119}', leaf)
          and not leaf.endswith('.') and leaf.casefold() != instance.casefold())
    _need((_sha(decision), _sha(custody), _sha(offered)) == (order, grant, fixed))
    # Full schema, original order, operator, process, canonical bytes and the
    # purpose are still checked by direct28_final.authorities before FILE_CREATE.
    a, b = json.loads(decision), json.loads(custody)
    _need(a['fixed']['once'] == once and b['once'] == once and b['fixed_pin'] == order)
    _need(b['custody_basis'] == basis and b['root_leaf'] == leaf)
    _need(_identity(tuple(b['parent_id'])) == anchor)
    _need(type(a['not_before_ns']) is type(a['until_ns']) is int and
          first <= a['not_before_ns'] <= now < a['until_ns'] <= last)
    return (_DIRECT, order, grant, runtime), anchor, leaf, once


def _new_id(key, volume, prior):
    _need(_identity(key)[0] == volume and key not in prior)
    return key


def _finish(op, parent_id, leaf, once):
    # Exactly one bootstrap and one exclusive birth. No open-existing or cleanup.
    vol = _identity(parent_id)[0]
    with ExitStack() as active:
        root = _new_id(op.create(active, leaf), vol, (parent_id,))
        _need(_identity(op.identity()) == root)
        verdict, events, has_value, proof, consumed, tx = op.run()
        _need(verdict == _VERDICT and type(has_value) is bool and tx == once)
        _need(type(events) is tuple and len(events) == 4 and
              all(type(v) is int and v == 0 for v in events[2:]))
        _need(type(proof) is tuple and len(proof) == 11 and proof[0] == root)
        _need(all(_identity(k)[0] == vol for k in proof) and len(set(proof)) == 11)
        _need(parent_id not in proof)
        _new_id(consumed, vol, proof + (parent_id,))
        _need(_identity(op.identity()) == root)
        closed = _new_id(op.close_after_wait(), vol, proof + (parent_id, consumed))
    # The original root handle is closed. Verify all related identities relative
    # to the same retained ancestor, without ever reopening audit data streams.
    observed = op.retain(leaf, proof, consumed, closed)
    _need(type(observed) is tuple and len(observed) == 3 and
          tuple(map(_identity, observed)) == (root, consumed, closed))
    return verdict, events, has_value


class _Held:
    def __init__(self, d, base):
        self.d, self.base = d, base

    def create(self, active, leaf):
        d = self.d
        d.helper.bind(d.nt, d.ancestor, d.sid, d.ancestor_id)
        d.timely()
        d.root, d.root_id = d.helper.fresh(d.nt, d.ancestor, d.sid, d.label, leaf, True, active)
        d.state = 'prepared'
        return d.root_id

    def identity(self):
        d = self.d
        d.check_call(d.subject)
        return d.api.ident(d.nt, d.root)

    def run(self):
        d = self.d
        result = self.base.from_original(d, d.api)
        _need(d.state == 'verified')
        packet, ids, worker, binding = d.proof
        _need(packet == d.expected and d.spent['ids'] == ids and
              d.spent['child'] == worker and d.spent['binding'] == binding and
              d.spent['ticket'] == _sha(packet))
        return result, d.events, d.validated, ids, d.used_id, d.spent['once']

    def close_after_wait(self):
        self.d.complete()
        _need(self.d.state == 'recorded')
        return self.d.closed_id

    def retain(self, leaf, ids, consumed, closed):
        d = self.d
        helper, nt, sid = d.helper, d.nt, d.sid
        with ExitStack() as kept:
            helper.bind(nt, d.ancestor, sid, d.ancestor_id)
            root = helper.metadata(nt, d.ancestor, sid, leaf, True, ids[0], kept)
            used = helper.metadata(nt, root, sid, 'spent', False, consumed, kept)
            done = helper.metadata(nt, root, sid, 'closed', False, closed, kept)
            helper.after_vault(nt, sid, root, ids, d.api)
            result = tuple(d.api.ident(nt, h) for h in (root, used, done))
            helper.bind(nt, d.ancestor, sid, d.ancestor_id)
        d.state = 'finished'
        return result


def receive(*, decision, custody, submission, direct, original_order, active_script,
            supervisor, parent, support, handles, reader, request, image):
    """No direct handle, eligibility, trust pin or callback in the invocation."""
    global _TAKEN
    try:
        with _LOCK:
            _need(not _TAKEN)
            _TAKEN = True
        _need(type(_LOAD) is tuple and len(_LOAD) == 3)
        public, local, original = _LOAD
        _need(type(original) is tuple and len(original) == 4)
        trust, ancestor_id, leaf, once = _join(public, local, original[:3],
                                             decision, custody, submission, time.time_ns())
        _need(sys.platform == 'win32' and sys.flags.isolated and sys.dont_write_bytecode
              and sys.flags.utf8_mode and PureWindowsPath(sys.executable).is_absolute())
        _need(tuple(map(_sha, (direct, supervisor, parent, support, handles))) ==
              (_DIRECT, _SUPERVISOR, _PARENT, _SUPPORT, _HANDLES))
        table = dict(__name__='bound_direct28', __file__=__file__, __a23_original_binding__=trust)
        exec(compile(direct, '<pinned original operator>', 'exec', dont_inherit=True), table)
        m = SimpleNamespace(**table)
        api = m.module('supervisor', supervisor, _SUPERVISOR)
        base = m.module('parent', parent, _PARENT)
        helper = m.module('support', support, _SUPPORT)
        _need(public[1] == api.NS and api.NT == _HANDLES)
        d = m.Direct()
        nt = api.native(handles)
        d.nt, d.api, d.helper = nt, api, helper
        d.subject, d.pid, d.validated = object(), m.process(nt), None
        d.ancestor = original[3]
        d.script = m.original_path(original_order, api)
        _need(type(active_script) is str and active_script == d.script)
        d.actual_script, d.handles, d.entry = active_script, handles, submission
        d.req, d.image = m.check_bytes(request, api.REQ), m.check_bytes(image, m.IMAGE)
        d.reader = m.module('reader', reader, api.READER).inspect_once
        d.original_validate = m.validator(d.req, api)
        with ExitStack() as retained:
            token, d.sid, d.label = nt.my_user(retained)
            d.ancestor_id = helper.identity(api.ident(nt, d.ancestor))
            _need(d.ancestor_id == ancestor_id)
            d.fixed, approved_leaf, d.window = m.authorities(
                api, decision, custody, os.environ.get('CODEX_THREAD_ID'), submission,
                d.ancestor_id, d.label, d.pid)
            _need(approved_leaf == leaf and d.fixed['once'] == once)
            result = _finish(_Held(d, base), ancestor_id, leaf, once)
        return result
    except BaseException:
        return 'HOLD', None, None
