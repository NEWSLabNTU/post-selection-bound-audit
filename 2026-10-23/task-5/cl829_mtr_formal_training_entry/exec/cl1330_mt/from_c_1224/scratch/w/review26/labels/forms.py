"""Pickles as other writers leave them, read by labels41.Scene."""
from common_odd import *
import pickletools, warnings, types
warnings.simplefilter('always')
s = T.scene(0, 5, True, np.float32)
s['metadata'].update(count=np.int64(3), far=np.float32(1.5), name=np.str_('a'))
s['tracks'][list(s['tracks'])[0]]['state']['odd'] = np.asfortranarray(np.zeros((91, 2), '<f4'))


def same(a, b):
    if isinstance(a, dict):
        return type(b) is dict and list(a) == list(b) and all(same(a[k], b[k]) for k in a)
    return np.array_equal(a, b) and np.asarray(a).dtype == np.asarray(b).dtype


def old(b):
    """The names numpy 1.x gives. Protocol 0-3: newline-ended global; 4 and 5: counted short strings."""
    for new in ('numpy._core.multiarray', 'numpy._core.numeric'):
        was = new.replace('_core', 'core')
        b = b.replace(b'c' + new.encode() + b'\n', b'c' + was.encode() + b'\n')
        b = b.replace(b'\x8c' + bytes([len(new)]) + new.encode(), b'\x8c' + bytes([len(was)]) + was.encode())
    return b


def unframed(x, protocol):
    """Protocol 4 and 5 count bytes per frame; without frames the exchange of names is valid."""
    f = io.BytesIO()
    p = pickle._Pickler(f, protocol)                         # the python one: its framer can be silenced
    p.framer.start_framing = lambda: None
    p.framer.end_framing = lambda: None
    p.dump(x)
    return f.getvalue()


for protocol in range(2, 6):
    for name, b in (('numpy 2.x', pickle.dumps(s, protocol)), ('numpy 1.x', old(unframed(s, protocol)))):
        names = {a for o, a, _ in pickletools.genops(b) if o.name == 'GLOBAL'} | {a for o, a, _ in pickletools.genops(b) if isinstance(a, str) and a.startswith('numpy')}
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter('always')
            try:
                x = L.Scene(io.BytesIO(b)).load()
                got = 'read, same %s' % same(s, x)
            except Exception as e:
                got = '%s: %s' % (type(e).__name__, e)
        print(protocol, name, got, sorted(names)[:4], [str(v.message)[:60] for v in w][:2])

# the converter's own dictionary class, and what else could stand in such a file
name = 'metadrive.scenario.scenario_description'
m = types.ModuleType(name)
m.ScenarioDescription = type('ScenarioDescription', (dict,), dict(__module__=name))
m.MetaDriveType = type('MetaDriveType', (str,), dict(__module__=name))
sys.modules.update({name: m, 'metadrive': types.ModuleType('metadrive'), 'metadrive.scenario': types.ModuleType('metadrive.scenario')})
plain, dressed, typed = m.ScenarioDescription(s), m.ScenarioDescription(s), dict(s, kind=m.MetaDriveType('VEHICLE'))
dressed.note = 'an attribute of the object'
files = {k: pickle.dumps(v, 4) for k, v in dict(plain=plain, with_an_attribute=dressed, another_class=typed).items()}
for k in (name, 'metadrive', 'metadrive.scenario'):
    del sys.modules[k]
for k, b in files.items():
    try:
        x = L.Scene(io.BytesIO(b)).load()
        print('metadrive', k, type(x).__name__, same(s, {a: v for a, v in x.items() if a != 'kind'}))
    except Exception as e:
        print('metadrive', k, type(e).__name__, e)
