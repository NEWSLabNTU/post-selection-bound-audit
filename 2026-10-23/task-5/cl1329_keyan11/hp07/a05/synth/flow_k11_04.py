"""PC only. Research 11, HP07-a05. Build the synthetic three-seed flow script for 241 from the
a05 bound archive (my build), research 10's host.src / bridge.src / fixture.py, CL253's combo05.zip
and my derived driver trio_k11_01.src. Synthetic data and random weights only.

Differences from flow_k11_02.py (which tested the a04 code plus one variable):
  - the code under test is the a05 archive itself, and the sandbox table is read from the a05
    origin_outer.py with nothing added by this builder;
  - the host side runs the a05 bind_projection at the first lease, with BASE/RUN pointed at the
    synthetic folder, and checks the result at the end;
  - two outputs: <name>.sh (save succeeds) and <name>_hold.sh (save is made to stop, flow must pass).

usage: python -I -B flow_k11_03.py <name> <T5>
"""
from pathlib import Path, PurePosixPath
import ast, io, zipfile, base64, hashlib, sys, difflib

name = sys.argv[1]
T = Path(sys.argv[2]).resolve()
OUT = Path(__file__).resolve().parent
D = T / 'cl1329_hp_origin/a05_synth'
H = lambda x: hashlib.sha256(x).hexdigest()


def edit(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)


def pinned(p, h):
    b = p.read_bytes()
    assert H(b).startswith(h), (p, H(b))
    return b


b = pinned(OUT.parent / 'origin/bound24_r2.zip', '5480fd24118e536b7c0e8cb1b6aa7a6bd01fa2dc956eab06dccc8fd6ec6cd62a')
z = zipfile.ZipFile(io.BytesIO(b))
v = zipfile.ZipFile(io.BytesIO(z.read('cl1312_hp_origin/code_only.zip')))
outer = z.read('cl1312_hp_origin/origin_outer.py')
o = outer.decode()
env = eval(o[o.index('ENV={') + 4:o.index('def need(')],
           {'str': str, 'Path': PurePosixPath, 'PY': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', '__builtins__': {}})
assert env['TORCHINDUCTOR_CACHE_DIR'] == '/tmp/torchinductor' and len(env) == 14
combo = pinned(T / 'cl1329_hp_combo/a05_synth/combo05.zip', '86ba79dea63bee8d1f939f40f146b7974e257d404541c506dcc3ea653b7b4326')
trio = pinned(OUT / 'trio_k11_02.src', '').decode()  # 04: driver with the restore read-back
grant = H(b'SYNTHETIC ONLY')
REAL = '694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'


def code_zip(hold):
    out = io.BytesIO()
    delta = []
    with zipfile.ZipFile(out, 'w') as q:
        for k in v.namelist():
            if not k.endswith('.py') and k != 'bound_seed2.json' or k == 'entry.py':
                continue
            orig = v.read(k)
            s = orig.decode().replace('HP07-a05', 'SYNTHETIC_ONLY').replace(REAL, grant)
            assert 'HP07-a04' not in s
            if k == 'hp07_fd.py':
                s += """
def bind_synthetic(r):
    global CODE,BASE,RUNTIME,OBJECTS
    assert r['run']=='SYNTHETIC_ONLY' and r['entry'].startswith('/home/thsxw/HP_SYNTH_ONLY_')
    CODE=r['entry']
    BASE=str(Path(CODE).parent/'output')
    RUNTIME=RUNTIME[:-1]+(CODE,)
    assert all(Path(CODE).parent in Path(x[2]).parents for x in r['objects'])
    OBJECTS=h(wire(r['objects'])).hex()
"""
            if k.endswith('/workers.py'):
                assert s.count('4817') == 2
                s = s.replace('4817', '2')
                s = edit(s, 'except BaseException as exc:\n                try:self.fault',
                         'except BaseException as exc:\n                import traceback;traceback.print_exc()\n                try:self.fault')
            if k.endswith('/sources.py'):
                s = s[:s.index("ROOT = ")] + "from pathlib import Path\nROOT=str(Path(__file__).resolve().parents[2])\n" + s[s.index('PRIVATE = '):]
                s = s[:s.index('def weight_path')] + """def weight_path(seed):
    return ROOT+'/random/'+str(seed)
""" + s[s.index('class Once:'):]
            if k.endswith('/ledger.py') and 'keyan10' in k:
                s = s[:s.index('def plan():')] + """def plan():
    import json
    from pathlib import Path
    yield from json.loads((Path(__file__).resolve().parents[2]/'synthetic.json').read_bytes())['objects']
""" + s[s.index('class Ticket:'):]
                s = edit(s, 'i={3:9637}.get(self.seq,self.seq-1 if 4<=self.seq<=9637 else self.seq) if self.seed is None else self.seq', 'i=self.seq')
            if orig != s.encode():
                delta.extend(difflib.unified_diff(orig.decode().splitlines(True), s.splitlines(True), 'a/' + k, 'b/' + k))
            if k.endswith('.py'):
                ast.parse(s)
            q.writestr(zipfile.ZipInfo(k), s.encode(), zipfile.ZIP_DEFLATED)
        raw = (D / 'fixture.py').read_bytes()
        ast.parse(raw)
        q.writestr(zipfile.ZipInfo('fixture.py'), raw, zipfile.ZIP_DEFLATED)
        t = edit(trio, '@HOLD@', repr(hold)).encode()
        ast.parse(t)
        q.writestr(zipfile.ZipInfo('trio.py'), t, zipfile.ZIP_DEFLATED)
        q.writestr(zipfile.ZipInfo('combo05.zip'), combo)
    return out.getvalue(), ''.join(delta).encode()


def bridge_text(hold):
    t = pinned(D / 'bridge.src', 'a2c5c9df').decode()
    t = edit(t, "with tempfile.TemporaryDirectory(dir='/home/thsxw',prefix='HP_SYNTH_ONLY_') as td:\n path=Path(td)\n",
             "HOLD=%r\nfor td in [tempfile.mkdtemp(dir='/home/thsxw',prefix='HP_SYNTH_ONLY_')]:\n path=Path(td);print('kept folder',td,flush=True)\n" % hold)
    # the a05 host routine, loaded from the a05 origin_outer.py; its BASE/RUN point at the synthetic folder
    t = edit(t, " seen=[]\n",
             " outer={}\n"
             " exec(compile(base64.b64decode('@OUTER@'),'origin_outer.py','exec'),outer)\n"
             " outer['BASE']=path;outer['RUN']='output'\n"
             " seen=[]\n")
    t = edit(t, "  print('synthetic',k,flush=True)\n",
             "  print('synthetic',k,flush=True)\n"
             "  if k=='lease20261006':print('host projection record',outer['bind_projection'](r,x),flush=True)\n")
    t = t.rstrip('\n') + "\n" + (
        " print('output',sorted((p.name,p.stat().st_size) for p in base.iterdir()),flush=True)\n"
        " pj=base/'projection'\n"
        " print('projection',sorted((p.name,p.stat().st_size) for p in pj.iterdir()) if pj.is_dir() else None,flush=True)\n"
        " assert (path/'output.projection').exists()==(not HOLD) and (pj/'committed').exists()==(not HOLD) and (base/'projection.held').exists()==HOLD\n"
        " if HOLD:print('held marker',(base/'projection.held').read_bytes().decode(),flush=True)\n"
        " else:print('host record',(path/'output.projection').read_bytes().decode().strip()[:200],flush=True)\n"
        " print('PROJECTION','held with marker, run unaffected' if HOLD else 'committed and bound by the host routine',flush=True)\n")
    return t.replace('@OUTER@', base64.b64encode(outer).decode())


host = pinned(D / 'host.src', '6aba84f9').decode()
for hold in (False, True):
    data, delta = code_zip(hold)
    s = host.split('proc=subprocess.run(')[0] + bridge_text(hold) + '\nHOST\n'
    s = edit(s, '/usr/bin/python3 -IBS', env['PATH'].split(':')[0] + '/python -IBS')
    s = edit(s, '@ENV@', repr(env))
    s = edit(s, '@CODE@', base64.b64encode(data).decode())
    s = edit(s, '@HASH@', H(data))
    ast.parse(s.split("<<'HOST'\n")[1].rsplit('\nHOST', 1)[0])
    stem = name + ('_hold' if hold else '')
    for n, raw in [(stem + '.diff', delta), (stem + '.sh', s.encode())]:
        with (OUT / n).open('xb') as f:
            f.write(raw)
        print(n, H(raw), len(raw))
