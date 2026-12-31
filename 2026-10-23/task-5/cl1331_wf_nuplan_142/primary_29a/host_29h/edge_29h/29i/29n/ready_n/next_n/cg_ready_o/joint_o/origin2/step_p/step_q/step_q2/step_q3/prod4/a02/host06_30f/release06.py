"""Host side of the measured P09 service. No command line or discovery.

Only the original admitting service may load this file, in its own fresh
interpreter, after authenticating this file and this role independently.
The eight immutable byte strings are software and comparison material.
This file cannot supply credentials, decide admission or create a channel.
"""
from functools import partial
from hashlib import sha256
from types import ModuleType


PINS = {
    'mount06.py': 'e610748d28eb4f865c1f6ec7215fcbad0aa767acac98d375d1648b67c3942764',
    'p09_load06.py': '0c7bf3e89eef2c428190b72bac8c47d277d0e2e5ca69e42952c2a62cb2310ede',
    'program_q7.py': 'c1090301b954b08bef4f7a480372a53a906bd7159da579d506b7fc01471d1765',
    'link_q5.py': '7bf593e9c1fb8a652b02827d0ce2d5fee70362178ac11af1bdeff139641226d2',
    'routes_q3.py': '198ffcdd08489afceefa1110df749c1bc1eb36ee1717bd7ee010140faa4414a0',
    'CATALOG_Q7.json': '8d33364cbc553ba9e7b408b49133f13c0b0061352dc6382feea8c12e1e782f02',
    'realbind.py': '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48',
    'REVIEW.tsv': '3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0',
}


def _software(parts):
    # Copy the map once, verify all before compiling even the first module.
    if type(parts) is not dict:
        raise ValueError('software map')
    view = parts.copy()
    if set(view) != set(PINS):
        raise ValueError('software set')
    for name, pin in PINS.items():
        raw = view[name]
        if type(raw) is not bytes or sha256(raw).hexdigest() != pin:
            raise ValueError('software origin: ' + name)
    return view


def _mount_module(raw):
    module = ModuleType('mount06')
    exec(compile(raw, 'mount06.py', 'exec', dont_inherit=True), vars(module))
    return module


def _bind(role, software, *, runtime, installation, peer_receipt, identities,
          approved, actual, index, files, independent, attest_loaded,
          attest_origins, process):
    # No fallback to files, process attributes, environment variables or CLI.
    # Keep the original activation checks authoritative. Fail before publication
    # if another role's channels or software are present.
    if role not in ('source', 'holder', 'parent', 'child'):
        raise ValueError('host role')
    if role == 'holder':
        if independent is not None:
            raise ValueError('holder separation')
    elif type(independent) is not tuple or len(independent) != 2:
        raise ValueError('independent handoff')
    if role in ('parent', 'child'):
        if type(process) is not tuple or len(process) != 4:
            raise ValueError('process channels')
    elif process is not None:
        raise ValueError('unexpected channels')
    material = _software(software)
    image = dict(program_bytes=material['program_q7.py'], link_bytes=material['link_q5.py'],
                 catalog=material['CATALOG_Q7.json'], route_bytes=material['routes_q3.py'],
                 original_code=material['realbind.py'], review_bytes=material['REVIEW.tsv'],
                 runtime=runtime, installation=installation, peer_receipt=peer_receipt,
                 identities=identities, approved=approved, actual=actual, index=index, files=files,
                 independent=independent, attest_loaded=attest_loaded, attest_origins=attest_origins,
                 process=process)
    return _mount_module(material['mount06.py']), material['p09_load06.py'], image


def source(*, software, live, batch, custody, witness, lease):
    """Keep the three returned callables in this process. No implicit prepare."""
    mount, entry, image = _bind('source', software, **live)
    api = mount.mount(entry)
    item = api.source06(image=image, batch=batch, custody=custody, witness=witness, lease=lease)
    # No closure sent through spawn. The only delivery entry fixes FIRST.
    return item.prepare, item.accept, partial(api.deliver06, item)


def holder(*, software, live, control, lease):
    """Return the installed single-member holder object to its original service."""
    mount, entry, image = _bind('holder', software, **live)
    return mount.mount(entry).holder06(image=image, control=control, lease=lease)


def supervisor(main_name, *, role, software, live, supply):
    """Use at file top level in the protected file, once in each interpreter.

    Pass that file's __name__ and its independently authenticated local role.
    On the child branch return to spawn. Do not run a target or call supply here.
    """
    if (main_name, role) not in (('__main__', 'parent'), ('__mp_main__', 'child')):
        raise ValueError('launch branch')
    mount, entry, image = _bind(role, software, **live)
    return mount.supervisor_entry(main_name, role=role, entry_bytes=entry,
                                  image=image, supply=supply)
