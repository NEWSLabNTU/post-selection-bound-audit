"""Holder side only, P06_F3_30N01. No CLI, writes, reissue, dispatch or independent verdict.

The original private caller authenticates the two 17-field projections and the
records below before entry. approval is the verified PC receipt identity, not
a request to forward another owner's message. prior preserves the PC wrapper's
ADMISSION stage separately from the SESSION call site. live is the same
order's current custody projection under the original exclusive handoff.
The return value is private to this invocation and the independent reviewer.
"""
import json
import os
from pathlib import Path
import stat


ORDER = 'P06_F3_30N01'
ORDER_PIN = '92ed724f88e97a1b11d28072514b8cbe5fffee9a001fa9eb16c6aa1e4d656ff5'
EXCEPTION = ('01a2c7a2-e647-7771-9019-c3f8352adfd2',
             '8adf375f1b3b89f395f2a7f1e51489c50c498b9b6b15f7e673c40383c689184f')
START = '2026-12-30T17:04:00+08:00'
END = '2026-12-31T17:04:00+08:00'
EXIT_0001 = '2026-12-30T18:11:07+08:00'
FRAMES_0001 = (('join06', 158), ('pair', 148), ('_bytes', 122), ('need', 55))


def prior_0001(meta, outer, *, issued_holder):
    """PC only. Use the coordinator's already authenticated #0001 meta.json and
    parsed outer result for the same issued request. Do not reopen any stream.
    The wrapper reported ADMISSION. Its exact stack locates the inner send_use
    after REVIEW and before the first exchange. It did not report HANDOFF.
    """
    try:
        if not (meta['n'] == 1 and meta['host'] == '10.4.42.241'
                and type(meta['rc']) is int and meta['rc'] == 1
                and meta['end'] == EXIT_0001 and outer['stage'] == 'ADMISSION'
                and 'HOLD' in outer.values() and 'ValueError' in outer.values()
                and tuple(map(tuple, outer['lines'])) == FRAMES_0001
                and issued_holder['order_id'] == ORDER and issued_holder['order_sha256'] == ORDER_PIN):
            raise ValueError
        return dict(order_id=issued_holder['order_id'], order_sha256=issued_holder['order_sha256'],
                    gate_path=issued_holder['gate_path'], stage=outer['stage'],
                    result='HOLD', error='ValueError', lines=[list(f) for f in outer['lines']],
                    session_stage='HANDOFF', session_call='send_use', exchange_entered=False,
                    rc=meta['rc'], exited_at=meta['end'])
    except Exception:
        raise ValueError('30Q original #0001 disposition unavailable') from None


def receive_30q(maker, *, data, evidence, prior, approval, assembly, event,
                locked, batch, custody, withdrawn, conflict):
    """At the existing pending use event. custody is the live keeper projection,
    not the keeper program or the later control-file readback. No generator send.
    """
    try:
        holder, desk = data['holder'], data['desk']
        auth = batch['authority']
        ns = assembly if isinstance(assembly, dict) else vars(assembly)
        head = ns['head'](locked)
        scope = custody['scope']
        maker.need(event[0] == 'use' and event[1]['expected_station'] == head['last'] + 1
                   and head == batch['station_head'] and head['length'] == batch['station_log']['length']
                   and custody['custodian'] == auth['custodian'] and custody['pc_log_id'] == auth['pc_log_id']
                   and all(scope[k] == v for k,v in ns['SCOPE'].items()), 'live custody')
        # use precedes admit. The signed order supplies the issue; do not
        # demand a future admission token or a control-file receipt here.
        if 'issue' in scope:
            maker.need(scope['issue'] == holder['order_id'], 'custody order')
        maker.need(custody['womd_clear'] is True and conflict is False and withdrawn is False,
                   'live conflict')
        live = dict(order_id=holder['order_id'], gate_path=holder['gate_path'],
                    unused=custody['unused'], exclusive=custody['exclusive'],
                    in_flight=custody['in_flight'], conflict=conflict, withdrawn=withdrawn)
        if 'file_id' in custody:
            live['file_id'] = custody['file_id']
        return reconfirm_30n01(maker, evidence=evidence, holder=holder, desk=desk, prior=prior,
                               live=live, approval=approval)
    except maker.Hold:
        raise
    except Exception:
        raise maker.Hold('30Q current custody unavailable') from None


def _read_original(maker, path, live, prior, fields):
    """Bind the approved directory, name and open descriptor before the sole read."""
    need = maker.need
    need(path.parent.resolve(strict=True) == path.parent, 'private parent')
    directory = os.open(path.parent, os.O_DIRECTORY | os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW)
    try:
        parent = os.fstat(directory)
        need(parent.st_uid == os.geteuid() and stat.S_IMODE(parent.st_mode) == 0o700
             and os.path.samestat(parent, path.parent.lstat()), 'private control')
        try:
            os.stat('attempt', dir_fd=directory, follow_symlinks=False)
        except FileNotFoundError:
            pass
        else:
            raise maker.Hold('attempt exists')
        entry = os.stat(path.name, dir_fd=directory, follow_symlinks=False)
        need(stat.S_ISREG(entry.st_mode) and entry.st_nlink == 1 and entry.st_uid == parent.st_uid
             and stat.S_IMODE(entry.st_mode) == 0o600, 'private original')
        # The current identity comes from the original site's exact directory entry.
        # Do not require a separate capture, or mislabel it as a historical identity.
        identity = maker.identity(entry)
        if 'file_id' in live:
            need(identity == tuple(live['file_id']), 'live identity')
        if 'file_id' in prior:
            need(identity == tuple(prior['file_id']), 'issuance identity')
        fd = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK,
                     dir_fd=directory)
        try:
            need(maker.checked_stat(directory, path.name, fd) == identity, 'before read')
            maker.current(fields, maker.now())
            with os.fdopen(fd, 'rb', closefd=False) as stream:
                raw = stream.read()
            need(len(raw) == identity[2] and maker.checked_stat(directory, path.name, fd) == identity
                 and os.path.samestat(parent, path.parent.lstat()), 'stable original')
            return raw, identity
        finally:
            os.close(fd)
    finally:
        os.close(directory)


def reconfirm_30n01(maker, *, evidence, holder, desk, prior, live, approval):
    """Use pinned purpose06_k. Return (same bytes, file identity, immutable projection).

    No existing_sha256 is asserted. The coordinator separately checks this packet
    against the independent records, on this buffer, before any use.
    """
    need = maker.need
    try:
        need(tuple(approval) == EXCEPTION, '30Q exception')
        need(type(holder) is dict and type(desk) is dict and holder is not desk
             and set(holder) == set(desk) == maker.FIELDS - {'existing_sha256'}
             and maker.canonical(holder) == maker.canonical(desk), 'original projections')
        x = dict(holder)
        need(maker.canonical({k:x[k] for k in maker.SCOPE}) == maker.canonical(maker.SCOPE)
             and x['order_id'] == ORDER and x['order_sha256'] == ORDER_PIN
             and x['owner'] == '负责人本人' and x['host'] == maker.HOST == maker.local_host()
             and x['unused'] is True and x['exclusive'] is True, 'original scope')
        need(maker.moment(x['valid_from']) == maker.moment(START)
             and maker.moment(x['valid_until']) == maker.moment(END), 'original interval')
        now = maker.now()
        maker.current(x, now)
        need(set(evidence) == set(maker.PINS) | {'order'}
             and maker.digest(evidence['order']) == ORDER_PIN
             and all(maker.digest(evidence[k]) == h for k,h in maker.PINS.items()), 'original evidence')
        # The mapping is specific to this wrapper, version and exact call stack.
        need(all(prior[k] == x[k] for k in ('order_id', 'order_sha256', 'gate_path'))
             and (prior['result'], prior['stage'], prior['error']) == ('HOLD','ADMISSION','ValueError')
             and tuple(map(tuple, prior['lines'])) == FRAMES_0001
             and (prior['session_stage'], prior['session_call']) == ('HANDOFF','send_use')
             and prior['exchange_entered'] is False and prior['exited_at'] == EXIT_0001
             and type(prior['rc']) is int and prior['rc'] == 1,
             'original disposition')
        exited = maker.moment(prior['exited_at'])
        need(maker.moment(x['accepted_at']) <= exited <= now, 'exit time')
        need(live['order_id'] == ORDER and live['gate_path'] == x['gate_path']
             and live['exclusive'] is True and live['unused'] is True and live['in_flight'] is False
             and live['conflict'] is False and live['withdrawn'] is False, 'current custody')
        plan = maker.absolute(x['registration_path'])
        target = Path(maker.absolute(x['gate_path']))
        need(target.name == ORDER + '.json' and plan != target and
             plan.parts[:3] == target.parts[:3] == ('/', 'home', 'thsxw'), 'original locations')
        import pwd
        need(pwd.getpwuid(os.geteuid()).pw_name == plan.parts[2], 'original account')
        common = maker.checked_module('common', evidence['common'])
        common.guard_path(str(plan))
        common.guard_path(str(target))
        raw, identity = _read_original(maker, target, live, prior, x)
        row = json.loads(raw.decode('utf-8'))
        stamp = maker.moment(row['recorded_at'])
        maker.current(x, stamp)
        # The original writer used UTC isoformat(). Compare a whole-second
        # exit record at its supplied precision without changing recorded_at.
        recorded = stamp if exited.microsecond else stamp.replace(microsecond=0)
        need(stamp.astimezone(maker.timezone.utc).isoformat() == row['recorded_at']
             and recorded <= exited and stamp <= now, 'original recorded_at')
        if 'recorded_at' in prior:
            need(row['recorded_at'] == prior['recorded_at'], 'issuance time')
        # All fields come from the original pinned sources and the two projections.
        # recorded_at is the original writer's time, not an independent historic pin.
        expected = dict(**maker.SCOPE, registration_path=str(plan), registration_sha256=maker.PLAN,
                        phrase='DEV-UNBLIND:%s:%s' % (maker.SCOPE['purpose'], maker.PLAN),
                        draft=False, owner=x['owner'], signature_source=maker.PINS['answer'],
                        application_sha256=maker.PINS['application'], decision_sha256=maker.PINS['decision'],
                        signature_a_sha256=maker.PINS['signature'],
                        signature_receipt_sha256=maker.PINS['signature_receipt'], prepared_by=maker.MAKER,
                        recorded_at=row['recorded_at'])
        for name in ('order_id','order_sha256','host','approved_at','accepted_at','valid_from','valid_until'):
            expected[name] = x[name]
        need(maker.canonical(expected) == raw, 'original full fields')
        maker.original_gate(common, row)
        maker.current(x, maker.now())
        projection = maker.canonical(dict(kind='RECONFIRM_30Q_NO_HISTORICAL_DIGEST',
                                          order=ORDER, fields=x, recorded_at=row['recorded_at'],
                                          current_sha256=maker.digest(raw)))
        return raw, identity, projection
    except maker.Hold:
        raise
    except Exception:
        raise maker.Hold('30Q reconfirmation stopped') from None
