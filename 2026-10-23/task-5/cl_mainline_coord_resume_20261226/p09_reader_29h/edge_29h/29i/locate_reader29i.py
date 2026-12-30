"""Read-only inventory inside an existing trusted P09 reader interpreter.

Pass only the public registry class and optional loader records. Each loader
record is (actual_module, bytes_used_for_compile), keyed by the 29H import
name. Never pass an instance, principal, permit, object directory or request.
"""
import hashlib
import inspect
import sys
from types import ModuleType


PINS = {
    'file29': 'a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205',
    'service_link': '054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b',
    'reader_edge29h': 'bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5',
}


def _module(name, record):
    module = sys.modules.get(name)
    if type(module) is not ModuleType:
        return {'status': 'NOT_LOADED'}
    path = vars(module).get('__file__')
    result = {'file': path if type(path) is str else None}
    if record is None:
        result['status'] = 'NO_LOADER_BYTES'
    elif (type(record) is not tuple or len(record) != 2
          or record[0] is not module or type(record[1]) is not bytes):
        result['status'] = 'UNBOUND_RECORD'
    else:
        actual = hashlib.sha256(record[1]).hexdigest()
        result['sha256'] = actual
        result['status'] = 'MATCH' if actual == PINS[name] else 'MISMATCH'
    return result


def _method(cls, name):
    # No dynamic attribute lookup, descriptor invocation or registry calls.
    member = inspect.getattr_static(cls, name, None)
    if member is None:
        return 'MISSING'
    implicit = () if isinstance(member, staticmethod) else (None,)
    if isinstance(member, (staticmethod, classmethod)):
        member = member.__func__
    if not inspect.isfunction(member):
        return 'UNVERIFIED'
    if (inspect.iscoroutinefunction(member) or inspect.isgeneratorfunction(member)
            or inspect.isasyncgenfunction(member)):
        return 'INCOMPATIBLE'
    try:
        inspect.signature(member, follow_wrapped=False).bind(*implicit)
    except (ValueError, TypeError):
        return 'INCOMPATIBLE'
    return 'SIGNATURE_ONLY'


def locate(*, registry_type=None, loader_records=None):
    """Return administrative metadata only. No installation search or service ping."""
    records = {} if loader_records is None else loader_records
    if type(records) is not dict:
        raise TypeError('expected plain loader record map')
    registry = {'status': 'NOT_SUPPLIED'}
    if registry_type is not None:
        if not isinstance(registry_type, type):
            raise TypeError('expected a public registry class')
        registry = {name: _method(registry_type, name) for name in ('current', 'locate')}
    return {
        'python': sys.executable,
        'version': tuple(sys.version_info[:3]),
        'platform': sys.platform,
        'modules': {name: _module(name, records.get(name)) for name in PINS},
        'registry': registry,
        'service_availability': 'UNVERIFIED',
    }
