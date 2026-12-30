"""P06 / 29H review library. No entry point, transport, installation or output files.
One call per source. Only the separately authorized original channel can supply
live inputs. No credential or evidence of deployment is inferred here.
"""
import hashlib
import json
from functools import partial
from types import ModuleType

SPEC_SHA = '0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd'
DISKS, RUNTIME = 'disks', 'runtime_observed'
MISSING = {
    DISKS: frozenset(('home_parent_missing', 'evo_parent_missing', 'control_missing',
                      'home_device_missing', 'evo_device_missing', 'interval_absent')),
    RUNTIME: frozenset(('deployment_unconfirmed', 'bundle_not_deployed', 'bundle_missing',
                        'package_incomplete')),
}
HOLD = {
    DISKS: frozenset(('linux_only parent_permission readonly device_number unsupported_stack '
                      'partition parent_device controller not_direct unproven_transport physical_id '
                      'capacity write_sectors clock shared_device control_device scope interval '
                      'device_change counter_wrap linux_metadata_unavailable').split()),
    RUNTIME: frozenset(('scope witness_source template binding worker_env worker_python member_scope '
                        'interpreter_environment business_preloaded measure_incomplete business_imported '
                        'measure_shape deployed_origin').split()),
}
COMMON = frozenset(('source_binding', 'callback_fault', 'dependency_mode'))


class Invalid(Exception):
    pass


def require(ok, code):
    if not ok:
        raise Invalid(code)


def sha(buf):
    return hashlib.sha256(buf).hexdigest()


def canonical(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'),
                       allow_nan=False)+'\n').encode('utf-8')


def review(buf):
    require(type(buf) is bytes and sha(buf) == SPEC_SHA, 'template')
    return json.loads(buf)


def _bytes(spec, files, name):
    buf = files.get(name)
    require(type(buf) is bytes and sha(buf) == spec['bindings'][name], 'source_binding')
    return buf


def original(template, files, name):
    spec = review(template)
    # Internal callers only, literal names. No imports by search path from request fields.
    require(name in ('receive06.py','disks06.py','runtime06.py','witness.py'), 'source_binding')
    raw = _bytes(spec, files, name)
    mod = ModuleType(name[:-3])
    mod.__file__ = name
    exec(compile(raw, name, 'exec', dont_inherit=True), mod.__dict__)
    return mod


class _LazyWitness:
    """Only after 29F confirms the runtime and the deployed package."""
    def __init__(self, template, raw):
        self.template, self.raw = template, raw

    def measure(self, bundle):
        return original(self.template, {'witness.py':self.raw}, 'witness.py').measure(bundle)


def _one(template, files, kind, origin, synthetic, prepare):
    spec = review(template)
    require(type(origin) is str and origin.strip(), 'origin')
    request = spec['branches'][kind]
    def frame(state, code, packet=None):
        return canonical(dict(template=SPEC_SHA, kind=kind, origin=origin, synthetic=synthetic,
                              state=state, code=code, packet=packet))
    try:
        receiver = original(template, files, 'receive06.py')
        collector = original(template, files, 'disks06.py' if kind == DISKS else 'runtime06.py')
        try:
            read = prepare(spec, collector)
            packet = receiver.source_part(request, kind, origin, read)
        except collector.Missing as exc:
            code = str(exc)
            if code in MISSING[kind]:
                return frame('MISSING', code)
            return frame('HOLD', code if code in HOLD[kind] else 'callback_fault')
        return frame('OBSERVED', None, packet)
    except Invalid as exc:
        return frame('HOLD', str(exc) if str(exc) in COMMON else 'callback_fault')
    except Exception:
        # Never put exception text, partial samples or filenames on the administrative wire.
        return frame('HOLD', 'callback_fault')


def collect_disks(template, files, origin, *, interval_s, io):
    """io must be the synthetic system here. None denotes the unissued Linux candidate."""
    def prepare(spec, collector):
        if interval_s is None:
            raise collector.Missing('interval_absent')
        return partial(collector.disks, interval_s=interval_s, io=io)
    return _one(template, files, DISKS, origin, io is not None, prepare)


def collect_runtime(template, files, origin, *, deployed, context, stub):
    """deployed records a prior finding by the authorized holder. No deployment task."""
    synthetic = context is not None or stub is not None
    def prepare(spec, collector):
        require((context is None) == (stub is None), 'dependency_mode')
        if deployed is not True:
            raise collector.Missing('bundle_not_deployed' if deployed is False
                                    else 'deployment_unconfirmed')
        first = _bytes(spec, files, '01_s06_f3.in')
        raw = _bytes(spec, files, 'witness.py')
        witness = stub if synthetic else _LazyWitness(template, raw)
        return partial(collector.runtime_observed, first_template=first, witness_bytes=raw,
                       witness=witness, context=context)
    return _one(template, files, RUNTIME, origin, synthetic, prepare)
