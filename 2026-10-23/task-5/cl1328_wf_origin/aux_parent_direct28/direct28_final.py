"""A23 original operator. No CLI, service, signature, fallback or receipt discovery.

Only the approved original in-process loader may bind _TRUST at verified load time.
Tuple order: SHA of its verified direct source bytes, independent coordinator order SHA,
independent local custody authorization SHA, measured loaded interpreter SHA. No defaults or caller-set trust arguments.
There is no active binding in this delivery. No internal values are for publication.
"""
import ast
import ctypes as C
import hashlib
import json
import os
import re
import sys
import time
from contextlib import ExitStack, contextmanager
from pathlib import PureWindowsPath
from types import SimpleNamespace

_TRUST = globals().get('__a23_original_binding__')
COORD = '01a278fd-4f4d-72d1-9018-7cd1f5bd5826'
ORDER = '84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4'
DIRECTIVE = '2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e'
SUPPORT = 'affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c'
SUPERVISOR = '990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703'
PARENT = '57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070'
IMAGE = '0beabeba30226d5827debab34d911603805151e66a7a7ed0bee8288a2aa8210f'
VERDICT = 'RESTRICTED_WIRE_ONLY'


def need(ok):
    if not ok:
        raise PermissionError('RETAIN')


def digest(data):
    need(type(data) is bytes)
    return hashlib.sha256(data).hexdigest()


def is_pin(x):
    return type(x) is str and re.fullmatch('[0-9a-f]{64}', x) is not None and len(set(x)) > 1


def check_bytes(data, pin):
    need(is_pin(pin) and digest(data) == pin)
    return data


def module(label, data, pin):
    table = {'__name__': 'a23_' + label, '__file__': __file__}
    exec(compile(check_bytes(data, pin), '<reviewed ' + label + '>', 'exec'), table)
    return SimpleNamespace(**table)


def record(raw, pin, api):
    doc = json.loads(check_bytes(raw, pin).decode('ascii'))
    need(type(doc) is dict and api.wire(doc) == raw)
    return doc


def original_path(order, api):
    # Locate only the script reference in the independently pinned administrative order.
    claims = [line.split(' | ') for line in check_bytes(order, ORDER).decode('utf-8-sig').splitlines()
              if line.startswith('C3213 | ')]
    need(len(claims) == 1 and len(claims[0]) == 4)
    k, typ, ref, pin = claims[0]
    need(typ == 'exec' and ref.startswith('T5\\') and pin == api.REQ)
    rel = PureWindowsPath(ref[3:])
    need(not rel.drive and not rel.root and '..' not in rel.parts)
    return str(PureWindowsPath('D:/Codex/2026-10-23/task-5') / rel)


def validator(request, api):
    # Same source cut as PC41. Exclude the application entry unconditionally.
    src = check_bytes(request, api.REQ).split(b"<<'WF28_ONLY'\n")[1].split(b'\nWF28_ONLY\n')[0]
    tr = ast.parse(src)
    last = tr.body.pop()
    need(isinstance(last, ast.If) and last.test.comparators[0].value == '__main__')
    ns = {'__name__': 'a23_definitions_only'}
    exec(compile(tr, '<original contract>', 'exec'), ns)
    need(ns['MODE'] == 'SUMMARY' and len(ns['SLOTS']) == 906)
    return ns['validate']


def process(nt):
    # Bind the original local process including creation time, not a guessed PID.
    ft = C.c_uint64
    get_times = nt.api(nt.K, 'GetProcessTimes', nt.L, nt.H, *([C.POINTER(ft)] * 4))
    start, end, kernel, user = ft(), ft(), ft(), ft()
    need(get_times(nt.proc(), C.byref(start), C.byref(end), C.byref(kernel), C.byref(user)))
    return [os.getpid(), start.value]


def scope(api, once):
    need(is_pin(once))
    return dict(operator=api.OP, account='thsxw', host=api.HOST, job=api.CHAIN,
                kind='SUMMARY', purpose=api.PURPOSE, instance=api.NS, n=1, once=once,
                base=api.ORIGINAL, reader=api.READER, request=api.REQ, image=IMAGE)


def authorities(api, external, local, operator, entry, ancestor, sid_text, pid):
    # Immutable authority pins come from the verified original launch context, never entry.
    self_pin, external_pin, local_pin, runtime_pin = _TRUST
    permit = record(external, external_pin, api)
    hold = record(local, local_pin, api)
    expected = scope(api, permit['fixed']['once'])
    first, last = permit['not_before_ns'], permit['until_ns']
    need(type(first) is type(last) is int and 0 < first <= time.time_ns() < last)
    need(is_pin(permit['transport_receipt']) and permit['runtime'] == runtime_pin)
    main = dict(issuer=COORD, decision='ALLOW_ONCE', directive=DIRECTIVE, original=ORDER,
                fixed=expected, path_ref='C3213', direct=self_pin, support=SUPPORT,
                supervisor=SUPERVISOR, parent=PARENT, writer=api.WRITER, handles=api.NT,
                timeout=120, interpreter_flags=['-IB', '-X', 'utf8'], runtime=runtime_pin,
                transport_receipt=permit['transport_receipt'], exclusive=True, unused=True,
                no_inflight=True, unrevoked=True, downstream_release=False,
                protected_marks=['spent', 'closed'], not_before_ns=first, until_ns=last)
    need(api.wire(main) == external)
    need(operator in (None, api.OP) and is_pin(hold['custody_basis']))
    root = hold['root_leaf']
    need(type(root) is str and root != api.NS)
    private = dict(scope=api.PURPOSE, account='thsxw', operator=api.OP,
                   custody_basis=hold['custody_basis'], fixed_pin=external_pin,
                   once=expected['once'], principal=sid_text, process=pid,
                   parent_id=ancestor, root_leaf=root, approved_runtime=sys.executable,
                   protected_ancestry=True, retain_after_close=True, single_original_call=True)
    need(api.wire(private) == local)
    # Compare the incoming fixed slice before any creation. Never populate expectations from it.
    need(type(entry) is bytes and entry == api.wire(expected))
    return expected, root, (first, last)


class Direct:
    """One instance constructed and retained only inside receive()."""
    def check_call(self, who):
        need(who is self.subject and who is not None and process(self.nt) == self.pid)
        self.helper.bind(self.nt, self.ancestor, self.sid, self.ancestor_id)
        self.helper.bind(self.nt, self.root, self.sid, self.root_id)

    def timely(self):
        need(self.window[0] <= time.time_ns() < self.window[1])

    @contextmanager
    def verified_private_loan(self, purpose, ns, req):
        a = self.api
        need(self.state == 'prepared' and (purpose, ns, req) == (a.PURPOSE, a.NS, a.REQ))
        self.check_call(self.subject)
        self.timely()
        self.state = 'loaned'
        # Expected bytes use independent approval, C3213, and the private FILE_CREATED proof.
        # The submitted slice uses its own bytes, actual source path and a live handle query.
        self.expected = a.wire(dict(self.fixed, script=self.script, root=self.root_id))
        actual = a.wire(dict(json.loads(self.entry), script=self.actual_script,
                             root=a.ident(self.nt, self.root)))
        need(actual == self.expected)
        self.loan = SimpleNamespace(expected=self.expected, offered=actual, anchor=self.root,
            nt_code=self.handles, absolute_script=self.script, sender=self.image,
            request=self.req, owner_sid=self.sid, exclusive_subject=self.subject,
            inspect_once=self.inspect_once, validate=self.validate)
        try:
            yield self.loan
            need(self.state == 'verified')
        finally:
            self.loan = None

    def binding(self, loan):
        need(self.state == 'loaned' and loan is self.loan)
        a = self.api
        return (a.ORIGINAL, a.WRITER, a.READER, a.NT, IMAGE, a.REQ, digest(self.expected),
                self.root_id, self.fixed['once'])

    def mark(self, name, data):
        # Two private, non-replaceable administrative records. Never the shared index.
        need(name in ('spent', 'closed'))
        with ExitStack() as w:
            h, key = self.helper.fresh(self.nt, self.root, self.sid, self.label, name, False, w)
            self.api.put(self.nt, h, self.api.wire(data))
            self.helper.bind(self.nt, h, self.sid, key, False)
        with ExitStack() as m:
            self.helper.metadata(self.nt, self.root, self.sid, name, False, key, m)
        return key

    def consume_once(self, who, packet, handles, worker, record_pin):
        need(self.state == 'loaned')
        self.state = 'hold'
        self.check_call(who)
        self.timely()
        need(packet == self.expected and type(handles) is tuple and len(handles) == 11)
        need(handles[0] == self.root_id and len(set(handles)) == 11)
        need(all(self.helper.identity(h)[0] == self.root_id[0] for h in handles))
        need(type(worker) is int and worker > 0 and worker != self.pid[0] and is_pin(record_pin))
        # Frozen supervisor calls this only with its just-flushed binding and actual child's PID.
        self.proof = (packet, handles, worker, record_pin)
        self.spent = dict(authorization=_TRUST[1], local=_TRUST[2], ticket=digest(packet),
                          once=self.fixed['once'], process=self.pid, child=worker,
                          ids=handles, binding=record_pin, time_ns=time.time_ns())
        self.used_id = self.mark('spent', self.spent)
        self.check_call(who)
        self.timely()
        self.state = 'spent'
        return True

    def validate(self, rows):
        need(self.state == 'inspecting' and self.validated is None)
        need(self.original_validate(rows) is True)
        self.validated = any(row[0] == 'VALUE' for row in rows)
        return True

    def inspect_once(self, n, pin, outer, mode, request, meta, out, err, valid):
        need(self.state == 'spent' and valid == self.validate and mode == 'SUMMARY')
        need(n == 1 and pin == self.api.REQ and request == self.req)
        self.state = 'inspecting'
        result = self.reader(n, pin, outer, mode, request, meta, out, err, valid)
        need(result == VERDICT and type(self.validated) is bool)
        facts = json.loads(meta)
        self.events = (facts['start'], facts['end'], outer, facts['rc'])
        self.state = 'checked'
        return result

    def record_once(self, who, proof, result):
        need(self.state == 'checked' and proof == self.proof and result == VERDICT)
        self.state = 'hold'
        self.check_call(who)
        need(self.events[2:] == (0, 0))
        # PC41 has saved the verdict but still holds all 11 objects here.
        # Defer final durable acceptance until their original handles have closed.
        self.state = 'verified'
        return True

    def complete(self):
        need(self.state == 'verified')
        self.state = 'hold'
        self.check_call(self.subject)
        self.helper.after_vault(self.nt, self.sid, self.root, self.proof[1], self.api)
        with ExitStack() as read:
            self.helper.metadata(self.nt, self.root, self.sid, 'spent', False, self.used_id, read)
            self.closed_id = self.mark('closed', dict(spent=digest(self.api.wire(self.spent)),
                observed=self.events, verdict=VERDICT, downstream_release=False, time_ns=time.time_ns()))
        self.state = 'recorded'


def receive(*, decision, custody, submission, held_ancestor, original_order, active_script,
            supervisor, parent, support, handles, reader, request, image):
    """Only the original authenticated in-process loader holds the trusted ancestor.
    Its measured code+runtime and independent administrative pins precede these inputs.
    The unbound module always stops before accessing a handle. No caller issues a permit.
    """
    try:
        need(type(_TRUST) is tuple and len(_TRUST) == 4 and all(map(is_pin, _TRUST)))
        need(len(set(_TRUST)) == 4)
        need(sys.platform == 'win32' and sys.flags.isolated and sys.dont_write_bytecode
             and sys.flags.utf8_mode and PureWindowsPath(sys.executable).is_absolute())
        api = module('supervisor', supervisor, SUPERVISOR)
        base = module('parent', parent, PARENT)
        helper = module('support', support, SUPPORT)
        nt = api.native(check_bytes(handles, api.NT))
        d = Direct()
        d.nt, d.api, d.helper = nt, api, helper
        d.subject, d.pid, d.validated = object(), process(nt), None
        d.ancestor = held_ancestor
        d.script = original_path(original_order, api)
        need(type(active_script) is str and active_script == d.script)
        d.actual_script, d.handles, d.entry = active_script, handles, submission
        d.req, d.image = check_bytes(request, api.REQ), check_bytes(image, IMAGE)
        d.reader = module('reader', reader, api.READER).inspect_once
        d.original_validate = validator(d.req, api)
        with ExitStack() as retained:
            # Keep the SID backing buffer alive across PC41's own token checks and closure.
            token, d.sid, d.label = nt.my_user(retained)
            d.ancestor_id = helper.identity(api.ident(nt, held_ancestor))
            d.fixed, leaf, d.window = authorities(api, decision, custody,
                os.environ.get('CODEX_THREAD_ID'), submission, d.ancestor_id, d.label, d.pid)
            helper.bind(nt, held_ancestor, d.sid, d.ancestor_id)
            d.timely()
            # UID or thread equality alone grants nothing. A fixed protected ancestor and
            # fixed leaf are mandatory before the first and only exclusive creation.
            with ExitStack() as active:
                d.root, d.root_id = helper.fresh(nt, held_ancestor, d.sid, d.label, leaf, True, active)
                need(d.root_id != d.ancestor_id)
                d.state = 'prepared'
                need(base.from_original(d, api) == VERDICT)
                d.complete()
            with ExitStack() as closed:
                helper.bind(nt, held_ancestor, d.sid, d.ancestor_id)
                root = helper.metadata(nt, held_ancestor, d.sid, leaf, True, d.root_id, closed)
                helper.metadata(nt, root, d.sid, 'closed', False, d.closed_id, closed)
            need(d.state == 'recorded')
            d.state = 'finished'
        return VERDICT, d.events, d.validated
    except BaseException:
        # No uncertain record can authorize a second call. Preserve the first originals.
        return ('HOLD', None, None)
