"""P09 CG(F0) host-side calling code for the existing trusted file.

No action on import. The admitting authority supplies one measured image per
fresh interpreter, the authenticated local role and its own live providers.
No paths, credentials, delegation, transport or permission are created here.
Do not place this file in either installed software tree.
"""
from hashlib import sha256
import json
import sys
from types import ModuleType

RELEASE = '7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32'


def _host(image):
    # The existing owner measured this nine-file image against DELTA06.
    # The pinned entry checks the remaining eight before using any of them.
    software = image.copy()
    entry = software.pop('release06.py')
    if type(entry) is not bytes or sha256(entry).hexdigest() != RELEASE:
        raise ValueError('host release')
    api = ModuleType('release06')
    exec(compile(entry, 'release06.py', 'exec', dont_inherit=True), vars(api))
    return api, software


def _local_plan(approved):
    """After graph activation only. Decode an independently admitted canonical
    document with the installed types. Never calculate or fill ticket fields.
    An existing local Plan must pass the identical installed validator.
    """
    transfer = sys.modules['transfer_o']
    if type(approved) is not bytes:
        transfer.plan_bytes(approved)
        return approved
    sup = transfer.sup
    fields = json.loads(approved)
    fields['tickets'] = tuple(sup.Ticket(**t) for t in fields['tickets'])
    for field in ('admin', 'private'):
        fields[field] = sup.Root(**fields[field])
    plan = sup.Plan(**fields)
    if transfer.plan_bytes(plan) != approved:
        raise ValueError('canonical approved plan')
    return plan


def source06(*, image, live, batch, custody, witness, lease):
    """Source owner only. Return two local calls, with no implicit preparation.
    Keep the original process and its Batch alive. No second acceptance path.
    """
    api, software = _host(image)
    prepare, accept, deliver = api.source(
        software=software, live=live, batch=batch, custody=custody,
        witness=witness, lease=lease)

    def commit(approved, reviewed):
        # reviewed comes only from the independent junction_o.review result.
        # Failure is final, including a malformed handoff before Batch.accept.
        nonlocal accept
        once, accept = accept, None
        plan = _local_plan(approved)
        if type(reviewed) is not bytes or sys.modules['transfer_o'].plan_bytes(plan) != reviewed:
            raise ValueError('independent review')
        if once is None or once(plan) is not True:
            raise ValueError('source acceptance')
        return deliver  # Installed 06-only callable, still inside the source.

    return prepare, commit


def holder06(*, image, live, control, lease):
    """Only the holder exposes admit, acquire, groups on its existing channel."""
    api, software = _host(image)
    return api.holder(software=software, live=live, control=control, lease=lease)


def supervisor06(main_name, *, role, image, live, supply):
    """Top level of the original protected file in both authenticated roles.
    No child provider call until the installed loader is invoked by _boot.
    """
    api, software = _host(image)

    def current(seed):
        fields = dict(supply(seed))
        fields['plan'] = _local_plan(fields['plan'])
        return fields

    return api.supervisor(main_name, role=role, software=software, live=live,
                          supply=current)
