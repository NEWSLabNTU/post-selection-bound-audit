"""The bytes to be deployed against the bytes rehearsed: rehearsal 04 (code, hand-over) and seg1x 01 (switch)."""
import hashlib, io, json, re, tarfile
from pathlib import Path
D = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
def tars(path):
    out = []
    for h in re.findall(r"fromhex\('([0-9a-f]+)'\)", path.read_text()):
        if h.startswith('fd377a58'):
            with tarfile.open(fileobj=io.BytesIO(bytes.fromhex(h))) as t:
                out.append({m.name: t.extractfile(m).read() for m in t.getmembers()})
    return out
sent, = tars(D / 'scripts/rehearse_p7g_04.sh')
seg, = tars(D / 'scripts/rehearse_seg1x_01.sh')
for v, first, site in (('x', 'waiter_s06_x', True), ('d', 'waiter_s06', False)):
    code, pack = tars(D / ('release_handover_s06_%s/deploy_and_start_handover_241.sh' % v))
    assert code == {n[4:]: b for n, b in sent.items() if n.startswith('p7g/')}, v
    assert all(pack[n] == sent['handover/' + n] for n in ('handover.py', 'make_p7g_release.py')), v
    c = json.loads(pack['CONFIG_SEED_06.json'])
    assert c['segment_1_exit'].endswith('/%s/EXIT.json' % first) and bool(c['site']) == site and c['tool_sha256'] == sha(pack['make_p7g_release.py'])
    assert ('SITE.json' in pack) == site and (not site or json.loads(pack['SITE.json']) == {'allocator': 'expandable_segments:True'})
assert seg['handover/make_seg1x_release.py'] == (D / 'code/make_seg1x_release.py').read_bytes()
new, old = (json.loads((D / p).read_text()) for p in ('release_seg1x_EXAMPLE_T22816/RELEASE_P7_S06_X.json', 'release_s06_t/RELEASE_P7_S06.json'))
diff = sorted(k for k in new if new[k] != old[k])
w, o = (json.loads((D / p).read_text()) for p in ('release_seg1x_EXAMPLE_T22816/WAITER_CONFIG_S06_X.json', 'release_s06/WAITER_CONFIG_S06.json'))
released = dict(reversed(l.split('  ')) for l in (D / 'release_p7f/CODE_MANIFEST.sha256').read_text().splitlines())
now = {n: sha(b) for n, b in code.items() if n.endswith('.py')}
print('CHECK code and hand-over of both packages equal rehearsal 04; switch tool equals rehearsal seg1x 01')
print('CHECK changed against the released 16 files:', sorted(n for n in now if now[n] != released.get(n)))
print('CHECK segment 1 release differs in', diff, 'waiter config in', sorted(k for k in w if w[k] != o[k]))
