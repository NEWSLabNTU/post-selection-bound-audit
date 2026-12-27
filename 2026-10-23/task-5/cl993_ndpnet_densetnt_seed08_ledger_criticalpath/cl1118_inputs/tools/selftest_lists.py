"""Run the PC-only half of check_cl1118.py (index lists, expected values, controls) before any server call, and the row pass of
the ledger script on a small made-up ledger. Usage: python -B selftest_lists.py <out txt (new)>"""
import json, re, sqlite3, sys, tempfile, io, contextlib, hashlib
from pathlib import Path
H = Path(__file__).resolve().parent.parent
src = (H / 'tools/check_cl1118.py').read_text(encoding='utf-8'); head, rest = src.split("\nrecs = [txt(p)", 1)
g = {'__file__': str(H / 'tools/check_cl1118.py'), '__name__': 'selftest'}; buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(head, 'head', 'exec'), g)
    tail = rest.split("\nd = lists(); ", 1)[1].split("\nsay('FEATURE_NAMES'", 1)[0]
    exec(compile('d = lists(); ' + tail, 'tail', 'exec'), g)
    print('EXPECTED rows', sum(x['actions'] for x in g['TABLE']), 'kinds', g['KIND'], 'stage', re.findall(r'^ARCHIVE (\w{64})$', g['STAGE'], re.M), 'descriptors', [k for k in g['MAN']['files'] if k.endswith('.pb')])
    # the remote row pass on a made-up two-window ledger: once right, once with one actor changed
    sh = (H / 'scripts/ledger133_cl1118.sh').read_text(encoding='utf-8'); py = re.findall(r"<<'PY'\n(.*?)\nPY\n", sh, re.S)[0]
    sys.path.insert(0, str(g['WK'])); from shared_actions import actions
    for name, harm in (('right', None), ('one actor changed', 'x'), ('one row missing', 'm')):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t); (t / 'entry').mkdir(); (t / 'native_v1').mkdir(); (t / 'entry/shared_actions.py').write_bytes((g['WK'] / 'shared_actions.py').read_bytes())
            two = sorted(g['TABLE'], key=lambda r: r['actions'])[40:42]; (t / 'native_v1/windows.jsonl').write_bytes(('\n'.join(json.dumps(r) for r in two) + '\n').encode())
            p = t / 'predictions.sqlite'; c = sqlite3.connect(p)
            c.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)'); c.execute("insert into metadata values ('checkpoint_sha256','\"ab\"')")
            c.execute('CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,sdc_id INTEGER,anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID')
            rows = [['densetnt', 20261006, 'ab', r['window_id'], r['sdc_id'], 20, k, json.dumps(i), o, j, 0, b'', b''] for r in two for k, i, o, j in actions(r)]
            if harm == 'x': rows[3][7] = json.dumps([1] + json.loads(rows[3][7])[1:])
            if harm == 'm': rows = rows[:-1]
            c.executemany('insert into predictions values (?,?,?,?,?,?,?,?,?,?,?,?,?)', rows); c.commit(); c.close()
            sys.argv = ['x', str(p), '20261006']; b2 = io.StringIO()
            with contextlib.redirect_stdout(b2): exec(compile(py.replace("Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')", 'Path(%r)' % str(t)), 'remote', 'exec'), {})
            print('STANDIN', name, 'rows put in', len(rows), [x for x in b2.getvalue().splitlines() if x.split()[0] in ('ROWS', 'WINDOWS', 'KINDS', 'TABLE_ACTIONS', 'WRONG', 'EXAMPLES')], 'side files', sorted(q.name for q in t.iterdir()))
    print('LISTS failed checks', g['state']['bad'], 'controls', g['state']['controls'], 'not as required', g['state']['control_bad'])
Path(OUT if (OUT := (H / 'outputs' / 'SELFTEST_01.txt')) else '').open('xb').write(buf.getvalue().encode()); print(buf.getvalue())
