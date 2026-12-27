"""CL1192 section 4: the 18 C-train files 118 -> lab share -> 241, every byte checked with the copy functions of CL1156 (copy_verified.py, unchanged). Opens no table, prints no value.
Usage: copy_ctrain.py relay|land|check|finalize <config.json>    config: source, relay, landing, receipts, digests
Exit 0 done; 5 a file of the same name is there that this job did not land; 6 a digest differs; 7 a receipt is missing or a landed file changed. Never overwrites, never deletes."""
import json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from copy_verified import copy_one, digest, now, put, say, stop  # noqa: E402
def wanted(cfg):
    w = {n: s for s, n in re.findall(r'^([0-9a-f]{64})  ((?:C_TRAIN|RECORDS)_\w+\.(?:npz|json))$', Path(cfg['digests']).read_text(), re.M)}
    if len(w) != cfg.get('count', 18): stop(2, f'{len(w)} files in the list of digests')
    return w
def main(mode, cfg):
    W, dst, rec = wanted(cfg), Path(cfg['landing']), Path(cfg['receipts']); src, mid = Path(cfg['source']), Path(cfg['relay']); c = dict(floor_bytes=None)
    a, b = (src, mid) if mode == 'relay' else (mid, dst); out = dst / 'LANDED_CL1192.json'
    if mode in ('relay', 'land'):
        b.mkdir(parents=True, exist_ok=True); rec.mkdir(parents=True, exist_ok=True); v = os.statvfs(b); say('FREE', b, v.f_bavail * v.f_frsize)
        for n, s in sorted(W.items()):
            r = rec / f'{n}.{mode}.json'
            if r.exists(): say('ALREADY', n); continue
            if (b / n).exists(): stop(5, f'{b / n} is there already; left as it is')
            size, got, _, sec, had, state, _ = copy_one(c, a / n, b / n, s)
            if mode == 'land': os.chmod(b / n, 0o444)
            put(r, dict(file=n, bytes=size, sha256=got, digest_of='target read back from disk', seconds=sec, resumed_from=had, ended=now())); say(mode.upper(), n, size, got, state)
    else:
        if mode == 'finalize' and out.exists(): stop(5, f'{out} exists')
        bad, files = [], {}
        for n, s in sorted(W.items()):
            if not (rec / f'{n}.land.json').exists() or not (dst / n).exists(): bad.append(f'{n} missing'); continue
            d = digest(dst / n, True); files[n] = dict(bytes=(dst / n).stat().st_size, sha256=d); say('CHECK', n, d, 'OK' if d == s else 'DIFFERENT')
            if d != s: bad.append(f'{n} digest differs')
        if bad: stop(7, '; '.join(bad))
        if mode == 'finalize': put(out, dict(task='CL1192', what='six C-train tables, their descriptions and per-record arrays, from 118 /mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables', written=now(), landing=str(dst), digests_from='TABLE_DIGESTS_01.txt', files=files)); os.chmod(out, 0o444); say('FINAL', out, digest(out, False), 'files', len(files))
if __name__ == '__main__': main(sys.argv[1], json.loads(Path(sys.argv[2]).read_text())); say('OK', sys.argv[1])
