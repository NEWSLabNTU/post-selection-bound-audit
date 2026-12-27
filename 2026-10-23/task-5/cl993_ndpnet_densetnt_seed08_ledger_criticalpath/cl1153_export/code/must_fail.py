"""CL1153: the required failures T-1 .. T-5, on a small exported file. Each case changes one thing in a copy and runs the verifier (or the
export). Usage: python -B must_fail.py <config.json> <seed> <folder of a finished small export> <work folder, new>
Exit 0 when the unchanged export passes and every changed copy is refused for its own reason."""
import hashlib, json, shutil, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np

cfg_path, seed, small, work = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]); work.mkdir(); here = Path(__file__).resolve().parent; failed = []
name = f'densetnt_{seed}'; data = (small / f'{name}_first30.bin').read_bytes(); index = [json.loads(x) for x in (small / f'{name}_windows.jsonl').read_text().splitlines()]; man = json.loads((small / f'{name}_manifest.json').read_text()); cfg = json.loads(cfg_path.read_text())


def case(title, want_code, want_text, blob=None):
    """blob given: a folder with that file, and with a manifest rewritten to agree with it, so that only the comparison with the source can refuse it"""
    d = work / title.split()[0]; d.mkdir()
    if blob is not None:
        (d / f'{name}_first30.bin').write_bytes(blob); lines = []
        for x in index:
            lines.append(json.dumps({**x, 'bytes_sha256': hashlib.sha256(blob[2933 * x['start']:2933 * (x['start'] + x['rows'])]).hexdigest()}) + '\n')
        (d / f'{name}_windows.jsonl').write_bytes(''.join(lines).encode())
        m = json.loads(json.dumps(man)); m['stream_sha256'] = hashlib.sha256(blob).hexdigest(); m['windows_index']['sha256'] = hashlib.sha256(''.join(lines).encode()).hexdigest(); (d / f'{name}_manifest.json').write_text(json.dumps(m))
        cmd = ['verify_first30.py', cfg_path, seed, d, d / 'result.json', '--skip-source-hash']
    else:
        c = json.loads(json.dumps(cfg)); c['ledgers'][seed].update(change); (d / 'config.json').write_text(json.dumps(c)); (d / 'out').mkdir(); cmd = ['export_first30.py', d / 'config.json', seed, d / 'out', '3']
    r = subprocess.run([sys.executable, '-B', str(here / cmd[0]), *map(str, cmd[1:])], capture_output=True, text=True); line = [x for x in r.stdout.splitlines() if x.startswith(('VERIFY', 'EXPORT_'))][-1:]
    ok = r.returncode == want_code and want_text in r.stdout and (blob is not None or not list((d / 'out').iterdir())); print('PASS' if ok else 'FAIL', title, '| exit', r.returncode, 'expected', want_code, '| text wanted:', want_text, '|', (line[0] if line else r.stderr[-300:])[:700], flush=True)
    if not ok: failed.append(title)


con = sqlite3.connect(Path(cfg['ledgers'][seed]['path']).as_uri() + '?mode=ro&immutable=1', uri=True); w0 = index[0]['window_id']
xy = con.execute("SELECT xy60 FROM predictions WHERE window_id=? AND action='S0'", (w0,)).fetchone()[0]; con.close(); n = len(data) // 2933; b = bytearray(data)
case('T0 nothing changed', 0, 'VERIFY PASS', bytes(data))
case('T1 one row fewer', 1, 'T-1 rows', data[:-2933])
half = bytearray(data); half[5:5 + 2880] = xy[:2880]; case('T2 first half of the whole block in row 0', 1, 'bytes differ from the source', bytes(half))
swap = bytearray(data); swap[2933:2 * 2933], swap[2 * 2933:3 * 2933] = data[2 * 2933:3 * 2933], data[2933:2 * 2933]; case('T3 rows 1 and 2 exchanged', 1, 'bytes differ from the source', bytes(swap))
keep = bytearray(swap); keep[2933:2937], keep[2 * 2933:2 * 2933 + 4] = data[2933:2937], data[2 * 2933:2 * 2933 + 4]; case('T3b rows 1 and 2 exchanged, running numbers kept', 1, 'bytes differ from the source', bytes(keep))
v = np.frombuffer(data, '<f8', 720 // 2, 5); k = next(i for i in range(360) if float(np.float32(v[i])) != v[i]); one = bytearray(data); one[5 + 8 * k:13 + 8 * k] = np.float64(np.float32(v[k])).tobytes(); case('T4 one double rewritten through single precision', 1, 'bytes differ from the source', bytes(one))
sc = bytearray(data); s = np.frombuffer(data, '<f8', 6, 5 + 2880); sc[5 + 2880:2933] = np.exp(s).tobytes(); case('T4b scores of row 0 replaced by their exponentials', 1, 'bytes differ from the source', bytes(sc))
h = cfg['ledgers'][seed]['sha256']; change = dict(sha256=('0' if h[0] != '0' else '1') + h[1:]); case('T5 listed source digest differs from the source', 3, 'EXPORT_REFUSED')
change = dict(bytes=cfg['ledgers'][seed]['bytes'] - 1); case('T5b listed source size differs', 3, 'EXPORT_REFUSED')
change = dict(receipt_sha256='0' * 64); case('T5c listed receipt digest differs', 3, 'EXPORT_REFUSED')
print('MUST_FAIL', 'PASS' if not failed else f'FAIL {failed}'); sys.exit(bool(failed))
