"""CL1194: the 18 C-train files along the chain 118 list -> share -> 241, the scripts' bundles, risky commands. PC files only, no server."""
import base64, hashlib, io, json, re, tarfile
from pathlib import Path
T5 = Path(__file__).resolve().parents[1]; CP = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'; R = CP / 'cl1192_ctrain_relay'
sha = lambda b: hashlib.sha256(b).hexdigest(); fails = 0
def row(n, got, want):
    global fails; ok = got == want; fails += not ok; print('OK  ' if ok else 'BAD ', n, '| observed', got, '| expected', want)
lst = R / 'code/TABLE_DIGESTS_01.txt'
row('list in the bundle folder is the accepted one', sha(lst.read_bytes()), sha((CP / 'cl1148_ctrain/final/TABLE_DIGESTS_01.txt').read_bytes()))
W = {n: s for s, n in re.findall(r'(?m)^([0-9a-f]{64})  ((?:C_TRAIN|RECORDS)_\w+\.(?:npz|json))\r?$', lst.read_text(encoding='utf-8'))}
row('files in the list', len(W), 18)
a = (CP / 'n0_entry/records/cl1192_ctrain_relay_01').read_text(encoding='utf-8', errors='replace')
b = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/8358_10.4.42.241/stdout.txt').read_text(encoding='utf-8', errors='replace')
def got(t, w): return {m[0]: (int(m[1]), m[2]) for m in re.findall(r'(?m)^\S+ ' + w + r' (\S+) (\d+) ([0-9a-f]{64}) COPIED\r?$', t)}
x, y = got(a, 'RELAY'), got(b, 'LAND'); c = dict(re.findall(r'(?m)^\S+ CHECK (\S+) ([0-9a-f]{64}) OK\r?$', b))
row('share digests equal the list', {n: v[1] for n, v in x.items()} == W, True)
row('241 digests equal the list', {n: v[1] for n, v in y.items()} == W, True)
row('241 second read equals the list', c == W, True)
row('sizes on the share and on 241 equal', {n: v[0] for n, v in x.items()} == {n: v[0] for n, v in y.items()}, True)
j = b[b.index('\n{\n') + 1:]; d, end = json.JSONDecoder().raw_decode(j)
row('mark lists the same files, sizes and digests', {n: (v['bytes'], v['sha256']) for n, v in d['files'].items()} == y, True)
row('mark digest from its printed text', sha(j[:end].encode()), re.search(r'([0-9a-f]{64})  \S+/LANDED_CL1192\.json', b).group(1))
for f in ('relay118_01.sh', 'land241_01.sh'):
    t = (R / 'scripts' / f).read_text(encoding='utf-8'); z = tarfile.open(fileobj=io.BytesIO(base64.b64decode(t.split("<<'B64'\n")[1].split('\nB64\n')[0])))
    S = {n: s for s, n in re.findall(r'(?m)^([0-9a-f]{64})  (\S+)$', t.split("<<'SUMS'")[1].split('\nSUMS\n')[0])}
    G = {m.name.lstrip('./'): z.extractfile(m).read() for m in z.getmembers() if m.isfile()}
    row(f + ' bundle equals its list', {n: sha(v) for n, v in G.items()} == S, True)
    row(f + ' bundle code equals the PC copy', all((R / n).read_bytes() == v for n, v in G.items() if n != 'config.json'), True)
    k = json.loads(G['config.json']); print('     config', f, {q: k[q] for q in sorted(k)})
    body = re.sub(r'(?m)^[A-Za-z0-9+/=]{40,}$', '', t)
    row(f + ' risky commands', re.findall(r'(?<![\w-])(rm|rmdir|mv|kill|pkill|killall|truncate|shred|dd|rsync)(?![\w-])', body), [])
    said = re.search(r'SCRIPT_SHA256 ([0-9a-f]{64})', a).group(1) if f.startswith('relay') else json.loads((T5 / 'cl131_post_seed2_tools/phase_b/ssh_log/8358_10.4.42.241/meta.json').read_text(encoding='utf-8'))['request_sha256']
    row(f + ' is the script that was sent', sha((R / 'scripts' / f).read_bytes()), said)
print('RESULT', 'PASS' if not fails else 'FAIL', 'bad rows', fails)
