"""Build only the common P12 source overlay, keyed by the original T5 archive paths.

Call overlay(workers, preloaded=...) before cell-specific pins and the outer
software manifest are computed. Nothing is written, imported from the payload
or launched. The cell owner still binds its own release and entry point.
"""
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[7]
A = 'cl1329_keyan11/primary_29a/'
H = A + 'p12_29h/'
I = H + 'link_h/29i/'
K = I + '29k/'
N = I + 'next/'
T = 'cl_mainline_coord_resume_20261226/takeover/'
ENTRY = H + 'r4/entry_h.py'
LINK = H + 'link_h/common_link.py'
WORLDS = I + 'worlds_i.py'
CHAIN = I + 'chain_i.py'
MEASURE = N + 'measured_next.py'
SUP = N + 'supervisor/supervise_p12_open.py'
TABLE = N + 'records/deps_next.tsv'
RUNTIME = N + 'supervisor/records/runtime_open.tsv'
PAIR = H + 'paired_h.py'
PLANE = A + 'plane_29d_r2/plane_29d.py'
REDUCE = A + 'block_29g/reduce_29g.py'

# Frozen predecessor pins are used only to select the input for this edit.
OLD = {
    PAIR: '27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b',
    PLANE: '2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71',
    REDUCE: '596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa',
    ENTRY: 'd8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c',
    LINK: '78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae',
    WORLDS: '86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a',
    CHAIN: '91026305205d4f1fe458332b9da1985035d5e1870948fba9b40511cdcdf76949',
    MEASURE: '6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b',
    SUP: 'ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e',
    TABLE: '4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01',
    RUNTIME: 'bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33',
}
CORE = {
    PAIR: (K + 'fast30p/paired_h.py', '3f74cdeea97bf91c4df30066680a2e2eec1586626e920f1b6e8ba4ef1ba256fa'),
    PLANE: (K + 'efficiency_pool/plane_29d.py', '76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555'),
    REDUCE: (K + 'efficiency_join/reduce_29g.py', 'b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f'),
    H + 'parts_30p.py': (K + 'fast30p/parts_30p.py', '96f49eab8a6d5aa3e13f3071b89914b647bf9dbc0711a824b2a31ad5a9f54415'),
    H + 'paired_pool.py': (K + 'efficiency_pool/paired_pool.py', 'bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1'),
    H + 'pool_parts.py': (K + 'efficiency_pool/pool_parts.py', 'f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2'),
    H + 'bound30p.py': (T + 'p12_speed30p/bound30p.py', '4b6a35de5948c7ac9323f05a3e93cc390c7331ce993b5fc394d1dee2a71043f2'),
    H + 'band_k.py': (T + 'p12_exact_band_k/band_k.py', 'b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659'),
}


def _source(path, expected):
    raw = (ROOT / path).read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError('source-' + path)
    return raw


def _once(data, old, new):
    if data.count(old) != 1:
        raise ValueError('source-binding-' + old)
    return data.replace(old, new, 1)


def overlay(workers, *, preloaded):
    """preloaded=True for owner-attached channels in the actual calling context.
    False requires an approved, clean, spawn-safe business-worker main. Only
    that worker starts the team before owner(run), never the outer supervisor.
    """
    if type(workers) is not int or workers < 2 or type(preloaded) is not bool:
        raise ValueError('explicit-parallel-mode')
    files = {dst: _source(*src) for dst, src in CORE.items()}

    def digest(path):
        return sha256(files[path]).hexdigest()

    def rebind(path, deps):
        s = _source(path, OLD[path]).decode('utf-8')
        for dep in deps:
            s = _once(s, OLD[dep], digest(dep))
        return s

    add = [(path, digest(path)) for path in CORE if path not in OLD]
    extra = json.dumps(add, ensure_ascii=True)[1:-1] + ','
    e = rebind(ENTRY, (PAIR, PLANE, REDUCE))
    files[ENTRY] = _once(e, 'SOURCES=[', 'SOURCES=[' + extra).encode()
    for path, dep in ((LINK, ENTRY), (WORLDS, LINK), (CHAIN, WORLDS)):
        files[path] = rebind(path, (dep,)).encode()
    m = rebind(MEASURE, (PAIR, PLANE, REDUCE, ENTRY, LINK, WORLDS, CHAIN))
    m = _once(m, 'COMMON=[', 'COMMON=[' + extra)
    # Check the binding on the very thread calling paired, before the reader.
    # An outer supervisor or a different import of parts_30p cannot supply it.
    head = 'def _job(take,reduce_world,report):'
    m = _once(m, head, 'from parts_30p import _current as _team30p\n\n' + head
              + f"\n    require(len(_team30p.get() or {{}})=={workers},'parallel-team')")
    files[MEASURE] = m.encode()
    changed = (PAIR, PLANE, REDUCE, ENTRY, LINK, WORLDS, CHAIN, MEASURE)
    if not preloaded:
        s = rebind(SUP, ())
        s = _once(s, '        owner(run)',
                  f'        with meter.link.paired_h.prestart(workers={workers}):\n'
                  '            owner(run)')
        files[SUP] = s.encode()
    for path, prefix in ((TABLE, ''), (RUNTIME, 'both\t')):
        deps = changed + ((SUP,) if path == RUNTIME and not preloaded else ())
        table = rebind(path, deps)
        end = '\r\n' if '\r\n' in table else '\n'
        for name, h in add:
            table = table.rstrip('\r\n') + end
            table += f'{prefix}common\t30p-{Path(name).stem}\t{name}\t{h}{end}'
        files[path] = table.encode()
    return files
