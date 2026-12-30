"""Load inside the authenticated, existing host only. No main block.

The protected launcher authenticates THIS source out of band. Normal spawn of
a reviewed file can call supervisor_entry in both its main and child branches.
A service with its own pre-target hook may directly mount and call arm_child06.
No credentials are carried in a bootstrap filename, environment or spawn args.
"""
import hashlib
import sys
from types import ModuleType

MODULE = 'p09_load06'
DIGEST = '5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80'


def mount(raw):
    """Publish only verified software under the same importable name in each process."""
    if type(raw) is not bytes or hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError('wrong adapter')
    if MODULE in sys.modules:
        raise ValueError('name already in use')
    mod = ModuleType(MODULE)
    exec(compile(raw, MODULE + '.py', 'exec', dont_inherit=True), vars(mod))
    if sys.modules.setdefault(MODULE, mod) is not mod:
        raise ValueError('changed module')
    return mod


def supervisor_entry(main_name, *, role, entry_bytes, image, supply):
    """Call from the existing protected file's top level, never from _boot.

    role comes from the actual authenticated service for THIS process, not from
    main_name. It remains subject to both attestors and the original channels.
    Child returns to spawn preparation. Only the existing supervisor may launch.
    """
    if (main_name, role) == ('__mp_main__', 'child'):
        return mount(entry_bytes).arm_child06(image=image, supply=supply)
    if (main_name, role) == ('__main__', 'parent'):
        return mount(entry_bytes).parent06(image=image, supply=supply)
    raise ValueError('unexpected launch context')
