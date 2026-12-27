"""Research 11, CL1329. PC-only generator for the DenseTNT K6 new number (attempt a03, revised option E:
tree E with D3 withdrawn, special edition bound at the real entry). Imports no entrant, opens no site,
starts nothing. Every source is read by digest; every edit is a counted replacement; originals stay
where they are. Output: a new folder under cl1329_keyan11/newnum/a03/.

Usage: python -I -B build_a03_01.py <T5 root> <output folder name (new)> <remedy file, T5-relative>
                                    <request file, T5-relative>
The remedy file is the owner's confirmation text for this number, the request file is the request he
confirmed. For a rehearsal build pass two placeholder files; the final build is made after his answer.
"""
import base64, difflib, hashlib, json, re, sys
from pathlib import Path

T5 = Path(sys.argv[1]).resolve()
NAME, REMEDY, REQUEST = sys.argv[2], sys.argv[3], sys.argv[4]
HOME = T5 / 'cl1329_keyan11/newnum/a03'
OUT = HOME / NAME
REL = 'cl1329_keyan11/newnum/a03/' + NAME
ATTEMPT = 'DenseTNT-CL1329-E9-a03'
PRED = 'cl131_post_seed2_tools/phase_b/ssh_log/9871_10.4.42.241/stdout.txt'
X = 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
PRE = 'cl436_womd_reader_implementation/'
DEV = PRE + 's12/records/cl885_candidate_and_A/candidate/dev35'
MAIN = PRE + 'k31_cl1027/cl1257_main/main_candidate_CL1318.py'
READER = PRE + 'k31_cl1027/cl1084_g/candidate/reader_r2.py'
OLD_MAIN = 'ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c'
OLD_READER = '1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd'
OLD_BUDGET = '0ea94553938f88a2fa7472746fd1f2a8dac0078709ea4ea6af9e5e61d12c3319'
OLD_LINK = 'aefb6181e1c5151fd5fe495da14941f4026e4e85802fad61d5dcae6641413522'
OLD_LINKS = 'de7e319f8eae74f14d1d55deb6d2568902be9be2f687d74f7aa41f1cfeb7fd8a'
OLD_NUM = '60863b71943673c6c7a2e8874e6c4f043768d4324bfb393170a550e0f28fd384'
OLD_ORA = 'b4f8c7c88997e247858eda13b9b1e81d1ddcde5caf806f72c67b08902326a869'
OLD_BIND = {'attempt': 'DenseTNT-CL1324-E9-a02', 'remedy': 'd2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d', 'remedy_request': '55ce6c39797f8aa1cc114ed57d27f3564d05fb5bc0fe3108f59df3af6e18c658', 'predecessor': '03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd', 'numeric': OLD_NUM, 'scope': 'E9', 'owner': 'cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c', 'request': '618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036', 'B5': '0eb54f95902b62e6deb5e55e04e1a64d5412337b00f7c082edaf3363c2993073', 'activation': 'd8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb', 'links': OLD_LINKS, 'coverage_code': OLD_ORA}
KIT = ('worker24.py', 'pair24.py', 'dependencies24.py', 'admin24.py', 'leg24.py', 'activation24.py', 'custody24.py', 'pc24.py')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()


def src(rel, digest):
    b = (T5 / rel).read_bytes()
    assert sha(b) == digest, ('source digest', rel, sha(b))
    return b


def edit(text, old, new, count=1):
    assert text.count(old) == count, ('count', old[:70], text.count(old), count)
    assert old != new
    return text.replace(old, new)


assert sys.flags.isolated and sys.dont_write_bytecode and not OUT.exists()
remedy = sha((T5 / REMEDY).read_bytes())
request = sha((T5 / REQUEST).read_bytes())
pred = sha(src(PRED, 'fcb85c881950e6a5995c40d1697ff88a3dd87d69ba53fffe7888761762ede270'))
assert len({remedy, request, pred, OLD_BIND['remedy'], OLD_BIND['remedy_request'], OLD_BIND['predecessor']}) == 6

# ---------------------------------------------------------------- tree A (what the 118 comparison called A)
base = T5 / 'cl1324_keyan10/dense/numeric_a02_r2'
over = T5 / 'cl1327_keyan10/dense'
pins = json.loads(src('cl1327_keyan10/dense/OVERLAY_r2.json', '9fb63d33e1e296e942de7127ce5db8cb00f323fef2ec92cfda2363512ab93a09'))
tree, origin = {}, {}
for p in sorted(base.rglob('*')):
    if p.is_file():
        n = p.relative_to(base).as_posix()
        tree[n], origin[n] = p.read_bytes(), 'a02_r2'
assert sha(tree.pop('FILES.json')) == OLD_NUM
del origin['FILES.json']
for n, h in pins.items():
    q = over / n
    if q.is_file():
        tree[n], origin[n] = q.read_bytes(), 'cl1327'
    assert sha(tree[n]) == h, ('overlay', n)
assert set(tree) == set(pins)
tree_a = dict(tree)

# ---------------------------------------------------------------- special edition (tree E, D3 withdrawn)
K6 = 'cl1329_keyan11/k6sim/treeC/'
SP = 'cl1329_keyan11/newnum/special_118_01/'
rec = (T5 / 'cl1329_keyan11/k6sim/records/fetch_so_a03_01.out').read_text('utf-8').splitlines()
so = base64.b64decode(''.join(rec[rec.index('BEGIN_SO_BASE64') + 1:rec.index('END_SO_BASE64')]), validate=True)
assert len(so) == 16080 and sha(so) == 'ac6ce0125627f3d97ac9b668ba06835c26aca2f92cea1a2be0e006194104a459'
special = {
    DEV + '/cl298/cl240_core.py': (src(K6 + 'files_D01/cl240_core.py', 'beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138'), 'tree E'),
    DEV + '/womdr/draws.py': (src(K6 + 'files_D01/draws.py', 'edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90'), 'tree E'),
    READER: (src(K6 + 'files_E01/reader_r2.py', '54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77'), 'tree E'),
    DEV + '/womdr/projection_bindings.py': (src(SP + 'projection_bindings.py', '385440dc49d5ec43823046221147e88d910bc7c71c7fc1a43c4bd102ccdc529d'), 'special 118'),
    MAIN: (src(SP + 'main_candidate_CL1318.py', '57999998665006c521ea58072cab9c1c025541f096c07d99fa30bb23f67ec4b5'), 'special 118'),
    DEV + '.tar.sha256': (src(SP + 'dev35.tar.sha256', 'e5c89ebd78edd75d0aee3f3d5e66558400a033f9a6a7d6b12a8eb0bfcf0201d7'), 'special 118'),
    DEV + '/cl298/menu28.c': (src('cl1328_keyan10/dense/menu28.c', '395f4d8000aa57024d13e7e542d9d3dd839a9ea9745d9dac0a81e0a207de77c4'), 'CL1328 source'),
    DEV + '/cl298/menu28.so': (so, 'built on 118 with gcc 12.3.0, the bytes of treeE, treeE2 and treeS1'),
}
for n, (b, why) in special.items():
    assert (n in tree) == ('menu28' not in n), n
    tree[n], origin[n] = b, why
assert sha(tree['k6r3/refit19.py']) == '0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e'
new_main, new_reader = sha(tree[MAIN]), sha(tree[READER])

# ---------------------------------------------------------------- budget, runtime, authority (64 h, new number)
t = tree['budget21_r2.py'].decode('utf-8')
assert sha(tree['budget21_r2.py']) == OLD_BUDGET
t = edit(t, 'LIMIT=48*3600\n', 'LIMIT=64*3600\n')
tree['budget21_r2.py'], origin['budget21_r2.py'] = t.encode('utf-8'), 'a03: LIMIT 64 h'
new_budget = sha(tree['budget21_r2.py'])
t = tree['runtime24.py'].decode('utf-8')
t = edit(t, OLD_BUDGET, new_budget)
tree['runtime24.py'], origin['runtime24.py'] = t.encode('utf-8'), 'a03: budget digest'
t = tree['authority24.py'].decode('utf-8')
assert sha(tree['authority24.py']) == '8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211'
t = edit(t, "    raise RuntimeError('inactive: new attempt and owner disposition required')\n", '')
t = edit(t, OLD_BUDGET, new_budget)
t = edit(t, "need(g['attempt']=='DenseTNT-CL1324-E9-a02')", "need(g['attempt']=='%s')" % ATTEMPT)
t = edit(t, "need(g['remedy']=='%s')" % OLD_BIND['remedy'], "need(g['remedy']=='%s')" % remedy)
t = edit(t, "need(g['remedy_request']=='%s')" % OLD_BIND['remedy_request'], "need(g['remedy_request']=='%s')" % request)
t = edit(t, "need(g['predecessor']=='%s')" % OLD_BIND['predecessor'], "need(g['predecessor']=='%s')" % pred)
t = edit(t, 'limit_s=172800,', 'limit_s=230400,')
tree['authority24.py'], origin['authority24.py'] = t.encode('utf-8'), 'a03: active, new number, 64 h'
for n in ('budget21_r2.py', 'runtime24.py', 'authority24.py', MAIN):
    compile(tree[n].decode('utf-8'), n, 'exec')
files_num = json.dumps({n: sha(b) for n, b in tree.items()}, sort_keys=True).encode()
new_num = sha(files_num)

# ---------------------------------------------------------------- oracle
t = src('cl1327_keyan10/dense/oracle/coverage24.py', '1f76149ad032337d5c1359ee1f5cb6625777be81e08400c22dd0babd36f5f99f').decode('utf-8')
t = edit(t, "MAIN='%s'" % OLD_MAIN, "MAIN='%s'" % new_main)
coverage = t.encode('utf-8')
files_ora = json.dumps({'coverage24.py': sha(coverage)}, sort_keys=True).encode()
new_ora = sha(files_ora)

# ---------------------------------------------------------------- bridge files that pin the main and reader
links_old = src('cl1324_keyan10/dense/LINKS.tsv', OLD_LINKS).decode('utf-8').splitlines()
rows = [r.split('\t') for r in links_old if r.startswith('E9\t')]
assert len(rows) == 23
where = {r[1]: (r[2], r[3]) for r in rows}
t = src(where['bridge/link18.py'][1], OLD_LINK).decode('utf-8')
t = edit(t, "MERGED='%s'" % OLD_MAIN, "MERGED='%s'" % new_main)
link18 = t.encode('utf-8')
t = src(where['bridge/site18_pc.py'][1], where['bridge/site18_pc.py'][0]).decode('utf-8')
t = edit(t, "LINK = '%s'" % OLD_LINK, "LINK = '%s'" % sha(link18))
t = edit(t, "MAIN = '%s'" % OLD_MAIN, "MAIN = '%s'" % new_main)
site18 = t.encode('utf-8')
t = src(where['bridge/reader.py'][1], where['bridge/reader.py'][0]).decode('utf-8')
t = edit(t, "READER='%s'" % OLD_READER, "READER='%s'" % new_reader)
reader = t.encode('utf-8')
bridge = {'bridge/link18.py': link18, 'bridge/site18_pc.py': site18, 'bridge/reader.py': reader}
out_rows = []
for role, n, h, p in rows:
    if n in bridge:
        h, p = sha(bridge[n]), REL + '/bridge_a03/' + n.split('/')[1]
    elif n == 'cl1257_main/main_candidate_CL1318.py':
        assert h == OLD_MAIN
        h, p = new_main, REL + '/numeric_a03/' + MAIN
    else:
        src(p, h)
    out_rows.append('\t'.join((role, n, h, p)))
links = ('\n'.join(out_rows) + '\n').encode('utf-8')
new_links = sha(links)

# ---------------------------------------------------------------- control kit, derived from e9_a02_r3
kit = {n: (T5 / X / 'cl1324_dense/e9_a02_r3' / n).read_bytes() for n in KIT}
assert sha(wire({n: sha(kit[n]) for n in KIT})) == 'd496e0eea944f154a5623677ae08414ee49816bb94ee942f6566933be777a474'
new_bind = dict(OLD_BIND, attempt=ATTEMPT, remedy=remedy, remedy_request=request, predecessor=pred,
                numeric=new_num, links=new_links, coverage_code=new_ora)
assert list(new_bind) == list(OLD_BIND)
code = {n: b.decode('utf-8') for n, b in kit.items()}
stage_a02 = sha(src('cl1324_keyan10/dense/stage_a02.json', '3994f45fee40aabcc0b0b5c2b20f0485984372a55cdbfd7fd3609892cd68607e'))

c = code['pc24.py']
c = edit(c, repr(OLD_BIND), repr(new_bind), 2)
c = edit(c, 'BIND02', 'BIND03', 3)
c = edit(c, "T=D.parents[2];X=D.parent;A=T/'cl1324_keyan10';C=X.parent/'cl1319_dense/C'",
         "T=D.parents[4];K=D.parent;X=T/'%s/cl1324_dense';A=T/'cl1324_keyan10';C=X.parent/'cl1319_dense/C'" % X)
c = edit(c, "NUM=A/'dense/numeric_a02_r2'", "NUM=K/'numeric_a03'")
c = edit(c, "ORA=A/'dense/oracle_a02'", "ORA=K/'oracle_a03'")
c = edit(c, "/DenseTNT_CL1324_E9_a02'", "/DenseTNT_CL1329_E9_a03'", 2)
c = edit(c, "need(D.name=='e9_a02_r3' and", "need(D.name=='e9_a03' and")
c = edit(c, "check(A/'OWNER_E9_A02.txt',u['remedy'])", "check(T/%r,u['remedy'])" % REMEDY)
c = edit(c, "check(A/'REQUEST_K6_CL1324.md',u['remedy_request'])", "check(T/%r,u['remedy_request'])" % REQUEST)
c = edit(c, "check(L.parent/'ssh_log/9715_10.4.42.241/stdout.txt',u['predecessor'])", "check(T/%r,u['predecessor'])" % PRED)
c = edit(c, """    old=take(A/'dense/stage_e9.json','caff18c3c0ec016e380295864d78836a254a677371400482e3d60baae8b3675b')
    need(set(u['pairs'])==set(old['pairs']) and len(set(u['pairs'].values()))==3)
    need(not set(u['pairs'].values()).intersection(old['pairs'].values()))
""", """    need(len(set(u['pairs'].values()))==3)
    for name,pin in (('stage_e9.json','caff18c3c0ec016e380295864d78836a254a677371400482e3d60baae8b3675b'),
                     ('stage_a02.json','%s')):
        old=take(A/'dense'/name,pin)
        need(set(u['pairs'])==set(old['pairs']))
        need(not set(u['pairs'].values()).intersection(old['pairs'].values()))
""" % stage_a02)
c = edit(c, "check(A/u['verdict'],u['review'])", "check(K/u['verdict'],u['review'])")
c = edit(c, "u['links']=='%s')" % OLD_LINKS, "u['links']=='%s')" % new_links)
c = edit(c, "need(u['numeric']=='%s')" % OLD_NUM, "need(u['numeric']=='%s')" % new_num)
c = edit(c, "need(u['coverage_code']=='%s')" % OLD_ORA, "need(u['coverage_code']=='%s')" % new_ora)
c = edit(c, "links=check(A/'dense/LINKS.tsv',u['links']).decode().splitlines()\n    need(len(links)==48)",
         "links=check(K/'LINKS_a03.tsv',u['links']).decode().splitlines()\n    need(len(links)==23)")
c = edit(c, "not any(n.startswith('DenseTNT-CL1324-E9') for n in os.listdir(j))",
         "not any(n.startswith(('DenseTNT-CL1324-E9','DenseTNT-CL1329-E9')) for n in os.listdir(j))")
c = edit(c, "'cl1324_e9a02_'", "'cl1329_e9a03_'", 2)
# Transport encoding of the staged bytes and of the control documents: base32 instead of base64.
# The SSH wrapper refuses any script in which a lower-case word such as 'su' stands between two
# non-word characters; a long base64 text contains '+' and '/' and meets that by chance (the r0
# stage script for 241 did). Upper-case base32 cannot. Content and digests of the staged files are unchanged.
c = edit(c, "data=base64.b64encode(zlib.compress(wire({n:base64.b64encode(b).decode() for n,b in content.items()}))).decode()",
         "data=base64.b32encode(zlib.compress(wire({n:base64.b64encode(b).decode() for n,b in content.items()}))).decode()")
c = edit(c, "data=json.loads(zlib.decompress(base64.b64decode(payload,validate=True)))",
         "data=json.loads(zlib.decompress(base64.b32decode(payload)))")
c = edit(c, """"printf '%s' '"+base64.b64encode(data).decode()+"' | base64 -d | "+""",
         """"printf '%s' '"+base64.b32encode(data).decode()+"' | base32 -d | "+""")
c = edit(c, 'u=take(A/release,pin)', 'u=take(K/release,pin)')
c = edit(c, 'rel,gpin=extra;bound(take(A/rel,gpin),gpin)', 'rel,gpin=extra;bound(take(K/rel,gpin),gpin)')
code['pc24.py'] = c

c = code['worker24.py']
c = edit(c, repr(OLD_BIND), repr(new_bind))
c = edit(c, 'BIND02', 'BIND03', 3)
c = edit(c, "<=time.time_ns()+172800*10**9)", "<=time.time_ns()+230400*10**9)")
code['worker24.py'] = c

c = code['admin24.py']
c = edit(c, "'DenseTNT_E9_CL1324_a02'", "'DenseTNT_E9_CL1329_a03'")
c = edit(c, 'terminal-fault-a02', 'terminal-fault-a03', 5)
code['admin24.py'] = c
code['leg24.py'] = edit(code['leg24.py'], "DenseTNT_CL1324_E9_a02'", "DenseTNT_CL1329_E9_a03'", 2)
code['pair24.py'] = edit(code['pair24.py'], "LINKS='%s'" % OLD_LINKS, "LINKS='%s'" % new_links)
new_kit = {n: v.encode('utf-8') for n, v in code.items()}
for n in ('activation24.py', 'custody24.py', 'dependencies24.py'):
    assert new_kit[n] == kit[n]
for n, b in new_kit.items():
    compile(b.decode('utf-8'), n, 'exec')
    for i, line in enumerate(b.decode('utf-8').splitlines(), 1):
        if re.search(r'CL1324|[-_]a02|E9_a02|48\*3600|172800', line):
            print('LEFT', n, i, line.strip()[:150])
bundle = sha(wire({n: sha(new_kit[n]) for n in KIT}))

# ---------------------------------------------------------------- write
def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as f:
        assert f.write(data) == len(data)
    assert path.read_bytes() == data


OUT.mkdir()
for n, b in tree.items():
    put(OUT / 'numeric_a03' / n, b)
put(OUT / 'numeric_a03/FILES.json', files_num)
put(OUT / 'oracle_a03/coverage24.py', coverage)
put(OUT / 'oracle_a03/FILES.json', files_ora)
for n, b in bridge.items():
    put(OUT / 'bridge_a03' / n.split('/')[1], b)
put(OUT / 'LINKS_a03.tsv', links)
for n, b in new_kit.items():
    put(OUT / 'e9_a03' / n, b)

changed = []
diffs = []
def record(label, old, new, note):
    changed.append(dict(file=label, old=sha(old) if old is not None else None, new=sha(new), note=note))
    if old is not None and b'\0' not in new:
        diffs.extend(difflib.unified_diff(old.decode('utf-8').splitlines(), new.decode('utf-8').splitlines(),
                                          'old/' + label, 'new/' + label, lineterm='', n=1))
for n in sorted(tree):
    if tree_a.get(n) != tree[n]:
        record('numeric/' + n.replace(PRE, ''), tree_a.get(n), tree[n], origin[n])
record('oracle/coverage24.py', (T5 / 'cl1327_keyan10/dense/oracle/coverage24.py').read_bytes(), coverage, 'main digest')
for n, b in bridge.items():
    record(n, (T5 / where[n][1]).read_bytes(), b, 'pins of the main and the reader')
for n in KIT:
    if new_kit[n] != kit[n]:
        record('kit/' + n, kit[n], new_kit[n], 'derived from e9_a02_r3')
put(OUT / 'CHANGES.diff', ('\n'.join(diffs) + '\n').encode('utf-8'))
build = dict(attempt=ATTEMPT, remedy_file=REMEDY, request_file=REQUEST, predecessor_file=PRED, bind=new_bind,
             bundle=bundle, numeric_members=len(tree), unchanged_from_tree_A=sum(tree_a.get(n) == tree[n] for n in tree),
             main=new_main, reader=new_reader, budget=new_budget, link18=sha(link18), site18_pc=sha(site18),
             bridge_reader=sha(reader), kit={n: sha(new_kit[n]) for n in KIT}, changed=changed,
             changes_diff=sha((OUT / 'CHANGES.diff').read_bytes()))
put(OUT / 'BUILD.json', json.dumps(build, indent=1, sort_keys=True).encode('utf-8'))
print('attempt', ATTEMPT)
print('numeric', new_num, 'members', len(tree), 'unchanged from tree A', build['unchanged_from_tree_A'])
print('oracle', new_ora)
print('links', new_links)
print('bundle', bundle)
for row in changed:
    print('CHANGED', row['file'], (row['old'] or 'absent')[:8], '->', row['new'][:8], '|', row['note'])
print('diff lines', len(diffs), 'BUILD.json', sha((OUT / 'BUILD.json').read_bytes()))
