"""Metadata checks relative to one retained Windows parent. No payload access."""
from contextlib import ExitStack
import ctypes as C
import re


def require(condition):
    if not condition:
        raise PermissionError('CUSTODY_HOLD')


def identity(row):
    require(type(row) in (list, tuple) and len(row) == 3)
    require(all(type(v) is int and 0 <= v < (1 << 32) for v in row))
    require(row[1] or row[2])
    return tuple(row)


def component(leaf):
    require(type(leaf) is str and re.fullmatch(r'[a-zA-Z0-9_][a-zA-Z0-9_.-]{0,119}', leaf))
    require(not leaf.endswith('.'))
    return leaf


def bind(nt, h, sid, expected, directory=True):
    key = identity(expected)
    size = 0 if directory else nt.info(h).lo
    require(nt.verify(h, sid, directory, 'protected object', key[0], size) == key)
    return key


def fresh(nt, parent, sid, label, leaf, directory, stack):
    h = nt.own(stack, parent, component(leaf), directory, label, 'first creation')
    key = identity(nt.verify(h, sid, directory, 'birth', nt.info(parent).volume, 0))
    return h, key


def metadata(nt, parent, sid, leaf, directory, expected, stack):
    # FILE_OPEN, READ_CONTROL | FILE_READ_ATTRIBUTES | SYNCHRONIZE, no data or enumeration.
    # Relative single component, no sharing, no inherited handle, no redirect at leaf.
    text = C.create_unicode_buffer(component(leaf))
    name = nt.Name(len(leaf.encode('utf-16-le')), C.sizeof(text), C.addressof(text))
    obj = nt.Attrs(C.sizeof(nt.Attrs), parent, C.pointer(name), 0x40, None, None)
    h, io = nt.H(), nt.IO()
    options = 0x00200020 | (1 if directory else 0x40)
    rc = nt.create(nt.ref(h), 0x00120080, nt.ref(obj), nt.ref(io), None,
                   0, 0, 1, options, None, 0)
    require(rc == 0)
    stack.callback(nt.close, h)
    require(io.information == 1)
    require(nt.info(parent).volume == identity(expected)[0])
    bind(nt, h.value, sid, expected, directory)
    return h.value


def after_vault(nt, sid, anchor, ids, api):
    # Called only after the sole reviewed supervisor returned and released its stack.
    require(len(ids) == 3 + len(api.NAMES) == 11)
    require(len(set(map(identity, ids))) == 11)
    bind(nt, anchor, sid, ids[0])
    with ExitStack() as held:
        inst = metadata(nt, anchor, sid, api.NS, True, ids[1], held)
        unit = metadata(nt, inst, sid, '0001_' + api.HOST, True, ids[2], held)
        for i, leaf in enumerate(api.NAMES, 3):
            parent = inst if leaf == 'index.jsonl' else unit
            metadata(nt, parent, sid, leaf, False, ids[i], held)
