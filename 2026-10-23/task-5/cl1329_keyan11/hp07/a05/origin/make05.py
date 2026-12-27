"""PC only. Research 11, HP07-a05. Build the a05 bound archive from the a04 one.
Never loads a candidate module, never issues a run.

Method = research 10's make04.py (a03 -> a04), written out in full:
  1. rename HP07-a04 -> HP07-a05 and pair1303_a04 -> pair1303_a05 in every member;
  2. the a05 edits (listed in EDITS below, each replacement counted);
  3. every digest of a changed member that another member pins is carried forward,
     and at the end no member may still hold the old digest of a changed member.

usage: python -I -B make05.py <T5> selftest   (no rename, no edit: must reproduce a04 byte for byte)
       python -I -B make05.py <T5> build      (writes bound24_r2.zip, bindings.json, bound.diff)
"""
import ast, difflib, hashlib, io, json, sys, zipfile
from pathlib import Path

D = Path(__file__).resolve().parent
T = Path(sys.argv[1])
MODE = sys.argv[2]
assert MODE in ('selftest', 'build')
A4 = T / 'cl1329_hp_origin/a04'
H = lambda b: hashlib.sha256(b).hexdigest()


def put(n, b):
    with (D / n).open('xb') as f:
        f.write(b)
    print(n, len(b), H(b))


def dump(o):
    return (json.dumps(o, indent=2) + '\n').encode()


def readzip(b):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        assert len(set(z.namelist())) == len(z.namelist())
        return {k: z.read(k) for k in z.namelist()}


def pack(m):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        for n, raw in sorted(m.items()):
            z.writestr(zipfile.ZipInfo(n), raw)
    return b.getvalue()


def edit(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)


def change(b):
    if MODE == 'selftest':
        return b
    return b.replace(b'HP07-a04', b'HP07-a05').replace(b'pair1303_a04', b'pair1303_a05')


def remap(b, m):
    for k, v in m.items():
        b = b.replace(k.encode(), v.encode())
    return b


def carry(old, new):
    """Carry digests forward until nothing moves. old/new: name -> bytes, new may hold extra names."""
    seen = {k: {H(old[k])} for k in old if k in new}
    for rounds in range(12):
        cur = {k: H(new[k]) for k in seen}
        m = {p: cur[k] for k in seen for p in seen[k] if p != cur[k]}
        nxt = {k: remap(x, m) if k.endswith('.py') else x for k, x in new.items()}
        if nxt == new:
            return new, rounds
        for k in seen:
            seen[k].add(cur[k])
        new = nxt
    raise AssertionError('digest carry did not settle')


b = (A4 / 'bound24_r2.zip').read_bytes()
assert H(b) == '0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
z = readzip(b)
B = 'cl1312_hp_origin/code_only.zip'
F = 'cl1312_hp_origin/files.json'
O = 'cl1312_hp_origin/origin_outer.py'
v = readzip(z[B])
u = {k: change(x) for k, x in v.items() if k != 'files.json'}
assert len(z) == 22 and len(u) == 53

S = 'cl1307_keyan10/hp/controller.py'
W = 'cl1307_keyan10/hp/workers.py'
P = 'cl1307_hp_heldout/parent_r2.py'
V = 'projection_vault.py'
EDITS = []
if MODE == 'build':
    vault = (D.parent / 'vault/projection_vault.py').read_bytes()
    assert H(vault) == 'cb5d7fda7c2e3a8ad0b2c52ce3855d9ce94cc86b4b8b6a83fcf685b2a1543277'
    assert V not in u
    u[V] = vault
    # controller: one optional holder, made after the intent record, sealed inside the CPU close, released at the end
    s = u[S].decode()
    s = edit(s, "    grant=GRANT;scope=SCOPE;run_id=RUN\n",
             "    grant=GRANT;scope=SCOPE;run_id=RUN\n    staging=None\n")
    s = edit(s, "            self.counter=Counter(self.fd)\n",
             "            try:\n"
             "                # HP07-a05: optional projection save. Any failure here leaves the run as it was.\n"
             "                if statv.f_bavail*statv.f_frsize>=100*2**30:\n"
             "                    from projection_vault import Quiet\n"
             "                    self.staging=Quiet(self.fd,sys.argv[2])\n"
             "            except Exception:self.staging=None\n"
             "            self.counter=Counter(self.fd)\n")
    s = edit(s, "        put(self.fd,'cpu.closed',wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()]))\n",
             "        cpu=wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()])\n"
             "        if self.staging is not None:self.staging.confirm(self.history,sha(cpu))\n"
             "        put(self.fd,'cpu.closed',cpu)\n")
    s = edit(s, "        finally:os.close(self.fd)\n",
             "        finally:\n"
             "            if self.staging is not None:self.staging.drop()\n"
             "            os.close(self.fd)\n")
    u[S] = s.encode()
    # workers: the forked child gives up its copy of the holder at once
    s = u[W].decode()
    s = edit(s, "                os.close(self.counter.fd)\n",
             "                os.close(self.counter.fd)\n"
             "                if self.staging is not None:self.staging.leave()\n")
    u[W] = s.encode()
    # parent: the two save points, both before the fork of the seed they belong to
    s = u[P].decode()
    s = edit(s, "        self.ws,self.triple = sources.shared(self.m,self.io1)\n",
             "        self.ws,self.triple = sources.shared(self.m,self.io1)\n"
             "        if site.staging is not None:site.staging.shared(self.triple,self.ws)\n")
    s = edit(s, "        pack,checks = project_seed(self.source,self.m,self.io1,seed,self.ws)\n",
             "        pack,checks = project_seed(self.source,self.m,self.io1,seed,self.ws)\n"
             "        if self.site.staging is not None:self.site.staging.seed(seed,pack,checks)\n")
    u[P] = s.encode()
    EDITS += [S, W, P, V]

u, rounds = carry(v, u)
print('guest carry rounds', rounds)
files = {k: H(x) for k, x in sorted(u.items())}
u['files.json'] = (json.dumps(files, indent=1) + '\n').encode()
blob = pack(u)
tree = H((json.dumps(sorted(files.items()), separators=(',', ':')) + '\n').encode())
combo = 'cl1307_hp_combo/combo.py'
spec = json.loads(z['projection.json'])
projected = dict(MANIFEST=H(u['files.json']), TREE=tree, BUNDLE=H(blob), LINK=H(u['hp07_fd.py']),
                 OBJECTS=spec['projected']['OBJECTS'], combo=H(u[combo]), parent=H(u[P]))
mp = {spec['projected'][k]: x for k, x in projected.items()}
plan = change(z['PLAN.tsv'])
if MODE == 'build':
    assert plan.count(b'HP07-a05') == 18 and b'HP07-a04' not in plan
mp[H(z['PLAN.tsv'])] = H(plan)
w = {k: remap(change(x), mp) if k.endswith('.py') else x for k, x in z.items()}
w[B], w[F], w['PLAN.tsv'] = blob, u['files.json'], plan
if MODE == 'build':
    s = w[O].decode()
    s = edit(s, "len(files)==53", "len(files)==54")
    s = edit(s, "len(z.namelist())==54", "len(z.namelist())==55")
    # cause of the a04 failure: torch 2.11 looks up the user name for its default cache folder
    # when deterministic mode is switched on, and the sandbox has no such user. The folder is
    # now named, inside the sandbox's private /tmp. No numeric effect (torch.compile is not used).
    s = edit(s, "'TMPDIR':'/tmp',", "'TMPDIR':'/tmp','TORCHINDUCTOR_CACHE_DIR':'/tmp/torchinductor',")
    s = edit(s, "def invoke(raw,site):\n",
             "def bind_projection(raw,fields):\n"
             "    \"\"\"HP07-a05. After the first lease record: if the guest committed a projection, bind it to\n"
             "    cpu.closed in one host record. Never raises; an absent projection leaves no record.\"\"\"\n"
             "    try:\n"
             "        def take(path,limit):\n"
             "            with os.fdopen(os.open(path,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:\n"
             "                st=os.fstat(f.fileno())\n"
             "                need(st.st_uid==os.geteuid() and st.st_nlink==1 and stat.S_ISREG(st.st_mode))\n"
             "                need(path.resolve(strict=True)==path and 0<st.st_size<=limit)\n"
             "                v=f.read(st.st_size+1)\n"
             "                need(len(v)==st.st_size and os.path.samestat(st,path.lstat()) and os.fstat(f.fileno()).st_ctime_ns==st.st_ctime_ns)\n"
             "                return v\n"
             "        domain=BASE/RUN\n"
             "        private(domain);private(domain/'projection')\n"
             "        manifest=take(domain/'projection'/'committed',32<<20)\n"
             "        ver,identity,history,closed,index=decode(manifest)\n"
             "        need(ver=='HP07-projection-v1' and identity==sha(raw))\n"
             "        need(set(index)=={'shared','20261006','20261007','20261008'})\n"
             "        cpu=take(domain/'cpu.closed',8192)\n"
             "        need(closed==sha(cpu) and history==fields[3]==decode(cpu)[0])\n"
             "        put(BASE/(RUN+'.projection'),wire([RUN,identity,history,closed,sha(manifest)]))\n"
             "        return True\n"
             "    except Exception:\n"
             "        return False\n"
             "\n"
             "def invoke(raw,site):\n")
    s = edit(s, "        put(BASE/(RUN+'.'+name),wire([RUN,sha(raw),time.time_ns(),fields]))\n",
             "        put(BASE/(RUN+'.'+name),wire([RUN,sha(raw),time.time_ns(),fields]))\n"
             "        if name=='lease20261006':bind_projection(raw,fields)\n")
    w[O] = s.encode()
    EDITS.append(O)
rows = []
for row in z['pins.tsv'].decode().splitlines():
    h, p = row.split('\t')
    n = p.replace('\\', '/')
    assert h == H(z[n])
    rows.append(H(w[n]) + '\t' + p + '\n')
w['pins.tsv'] = ''.join(rows).encode()
mp[H(z['pins.tsv'])] = H(w['pins.tsv'])
for k in w:
    if k.endswith('.py'):
        w[k] = remap(w[k], mp)
spec.update(plan=H(plan), pins=H(w['pins.tsv']), projected=projected)
for row in spec['modules'].values():
    row['sha256'] = H(w[row['path']])
for k, row in spec['files'].items():
    n = 'pins.tsv' if k.endswith('pins.tsv') else k
    row['review_only'] = H(w[n] if n in w else u[n])
w['projection.json'] = dump(spec)
if MODE == 'build':
    w['server_call.py'] = edit(w['server_call.py'].decode(), H(z['projection.json']), H(w['projection.json'])).encode()

# closing checks, as make04 and as research 10's bind.py made them
patch = []
for scope, old, new in [('guest', v, u), ('outer', z, w)]:
    for k, x in new.items():
        if k.endswith('.py'):
            ast.parse(x, feature_version=(3, 10))
            if MODE == 'build':
                assert b'HP07-a04' not in x and b'pair1303_a04' not in x, k
            for key, val in old.items():
                if val != new[key]:
                    assert H(val).encode() not in x, (k, key)
        if k != B and old.get(k) != x:
            path = scope + '/' + k
            patch.extend(difflib.unified_diff(old.get(k, b'').decode().splitlines(True), x.decode().splitlines(True), 'a/' + path, 'b/' + path))
for row in w['pins.tsv'].decode().splitlines():
    h, p = row.split('\t')
    assert h == H(w[p.replace('\\', '/')]), p
for d in spec['modules'].values():
    assert H(w[d['path']]) == d['sha256']
assert set(w) == set(z) and len(w) == 22
assert set(u) == set(v) | ({V} if MODE == 'build' else set())
assert json.loads(u['files.json']) == {k: H(x) for k, x in u.items() if k != 'files.json'}
bound = pack(w)
bindings = dict(projected, PLAN=H(plan), PINS=H(w['pins.tsv']), PROJECTION=H(w['projection.json']), BUNDLE24=H(bound),
                GRANT=spec['grant'], REVIEW=H(w['rhp21c.txt']), members={n: H(x) for n, x in w.items()})
if MODE == 'selftest':
    assert bound == b, 'selftest: archive differs from a04'
    assert dump(bindings) == (A4 / 'bindings.json').read_bytes(), 'selftest: bindings differ from a04'
    assert not patch
    print('SELFTEST PASS: a04 archive and bindings reproduced byte for byte', H(bound))
else:
    changed_guest = sorted(k for k in u if v.get(k) != u[k])
    changed_outer = sorted(k for k in w if z[k] != w[k])
    print('guest members', len(u), 'changed', len(changed_guest))
    print('outer members', len(w), 'changed', len(changed_outer))
    print('edited', EDITS)
    put('bound24_r2.zip', bound)
    put('bindings.json', dump(bindings))
    put('bound.diff', ''.join(patch).encode())
