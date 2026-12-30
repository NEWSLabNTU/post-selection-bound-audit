"""Local-only P06 frame parser. No transport, raw receipt creation or expected-runtime input."""
import hashlib
import json
from types import ModuleType

REQUEST_SOURCE = '453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1'
KINDS = ('disks','runtime_observed')


class Stop(Exception):
    pass


def need(ok, reason):
    if not ok:
        raise Stop(reason)


def fields(obj, names, reason):
    need(type(obj) is dict and set(obj)==set(names.split()), reason)


def load_review(raw):
    need(type(raw) is bytes and hashlib.sha256(raw).hexdigest()==REQUEST_SOURCE, 'review_source')
    module = ModuleType('request_h_r2')
    exec(compile(raw, 'request_h_r2.py', 'exec', dont_inherit=True), module.__dict__)
    return module


def parse_one(kind, frame, proof, *, template, request_source, receiver_source, route,
              admin, desk, synthetic):
    """Use the original, independently authenticated channel evidence for this lane.
    PC receives one original 29D projection only. No joining or generating approvals.
    Keep input bytes with the authorized desk. Only the three fixed fields can leave.
    """
    def report(state, code=None):
        return dict(kind=kind if kind in KINDS else None, state=state, code=code)
    try:
        need(type(kind) is str and kind in KINDS, 'kind')
        need(type(synthetic) is bool, 'mode')
        req = load_review(request_source)
        spec = req.review(template)
        if proof is None:
            return report('HOLD','no_receipt')
        fields(proof,'target kind template source frame_sha256 exit_code observed_ns reference synthetic',
               'receipt_fields')
        need(proof['target']==spec['target'] and proof['kind']==kind and
             proof['template']==req.SPEC_SHA and proof['source']==REQUEST_SOURCE, 'receipt_binding')
        need(proof['synthetic'] is synthetic, 'mode')
        need(type(proof['exit_code']) is int and proof['exit_code']==0, 'exit_unconfirmed')
        need(type(proof['observed_ns']) is int and proof['observed_ns']>0, 'timestamp')
        need(type(frame) is bytes and req.sha(frame)==proof['frame_sha256'], 'frame_bytes')
        ref = proof['reference']
        fields(ref,'receipt origin projection group','reference_fields')
        need(admin.digest(ref['receipt']) and admin.text(ref['origin']) and
             admin.text(ref['group']), 'reference')
        # Exact canonical form rejects duplicate names, non-finite values and trailing output.
        packet_frame = json.loads(frame.decode('utf-8'))
        need(req.canonical(packet_frame)==frame,'encoding')
        fields(packet_frame,'template kind origin synthetic state code packet','frame_fields')
        need(packet_frame['template']==req.SPEC_SHA and packet_frame['kind']==kind and
             packet_frame['origin']==ref['origin'],'frame_binding')
        need(packet_frame['synthetic'] is synthetic, 'mode')
        state, code, packet = (packet_frame[k] for k in ('state','code','packet'))
        if state in ('MISSING','HOLD'):
            codes = req.MISSING[kind] if state=='MISSING' else req.HOLD[kind] | req.COMMON
            need(type(code) is str and code in codes and packet is None and ref['projection'] is None,
                 'fault_shape')
            return report(state,code)
        need(state=='OBSERVED' and code is None and type(packet) is dict, 'observation')
        need(admin.digest(ref['projection']) and admin.pin(packet)==ref['projection'],'projection')
        branch = spec['branches'][kind]
        keys = ('parents','control') if kind=='disks' else ('bundle','interpreter')
        need(all(route[k]==branch[k] for k in keys), 'route')
        receive = req.original(template, {'receive06.py':receiver_source}, 'receive06.py')
        # Only this lane gets a packet and an independent reference. No costs/logs/expectation.
        result = receive.receive(admin, desk, None, route, {kind:packet}, {kind:ref})
        review = result['review']
        need(result['step']==spec['scope']['step'] and result['recipient']==spec['collector']
             and review[kind]=='STRUCTURE_ONLY'
             and all(value is None for k,value in review.items() if k!=kind), 'review_scope')
        return report('STRUCTURE_ONLY')
    except Stop as exc:
        return report('HOLD',str(exc))
    except (UnicodeError,json.JSONDecodeError):
        return report('HOLD','malformed')
    except Exception:
        return report('HOLD','invalid')
