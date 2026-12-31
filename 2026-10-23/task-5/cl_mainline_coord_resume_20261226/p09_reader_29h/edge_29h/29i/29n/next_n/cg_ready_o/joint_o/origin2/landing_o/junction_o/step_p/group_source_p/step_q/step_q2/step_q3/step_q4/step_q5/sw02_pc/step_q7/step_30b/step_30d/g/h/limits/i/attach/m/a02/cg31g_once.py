"""CL812 private 31G01 confirmation for the already consumed 241 apply grant."""

import json


def _cg31g(*, receipt, s, protected, take_model_once):
    """Bind in the trusted parent. No file access until installed application line 158.

    s is the original cg_supervisor_o module. protected[:2] are the independently
    retained 31G01 admin/private root triples. Only the custodian can supply
    take_model_once and enforce durable single use across process exits.
    """
    need = s.need
    admin, private = (s.Root(*item) for item in protected[:2])
    base = '/home/thsxw/wf_cg_dev_29o_a02'
    need(admin.path == base + '/admin' and private.path == base + '/private'
         and s.valid_hash(receipt) and callable(take_model_once), '31G apply binding')
    pending = (20261006, 20261007, 20261008)
    plan_pin = None

    def take_cg_once(*, grant_receipt, system, issue):
        nonlocal pending, plan_pin
        # Single serial apply child. Any refusal leaves the remaining group closed.
        current, pending = pending, ()
        need(current and type(system) is int and system == current[0]
             and type(grant_receipt) is str and grant_receipt == receipt
             and issue == f'P09_CG_31G01_{system}', '31G apply member')

        def record(kind):
            raw = s._read(admin, f'{system}.{kind}')
            row = json.loads(raw)
            need(type(row) is dict and s.wire(row) == raw, '31G original record')
            return row

        archive = record('archive')
        scope, tag = archive['scope'], archive['receipt']
        ticket = scope['ticket']
        need(s.valid_hash(tag) and s.valid_hash(scope['plan'])
             and (plan_pin is None or plan_pin == scope['plan'])
             and ticket['seed'] == system and ticket['issue'] == issue
             and s.valid_hash(ticket['expected_sha256']), '31G archive scope')
        plan_pin = scope['plan']
        custody = record('custody2-archived')
        need(custody['scope'] == scope
             and custody['value']['archive'] == custody['value']['sha256'] == tag,
             '31G independent archive')
        closed = record('closed')
        final = {k: v for k, v in closed.items() if k != 'accepted'}
        need(closed['accepted'] is True and type(final['exit']) is int
             and final['exit'] == 0 and final['scope'] == scope
             and s.digest(s.wire(final)) == tag, '31G closed')
        first = record('immutable-first')
        sealed = {k: v for k, v in final.items() if k != 'exit'}
        need(first['receipt'] == s.digest(s.wire(sealed))
             and s.valid_hash(final['output_sha256']), '31G first seal')

        # Custodian checks the original identity and consumes the grant-bound
        # release before opening. Never accept a path, receipt or result from argv.
        blob = take_model_once(grant_receipt=receipt, system=system, issue=issue,
                               root=private, name=f'{system}.cg-dev',
                               identity=tuple(first['identity']))
        need(type(blob) is bytes and len(blob) == first['identity'][2]
             and s.digest(blob) == final['output_sha256'], '31G model')
        pending = current[1:]
        return blob, closed

    return take_cg_once
