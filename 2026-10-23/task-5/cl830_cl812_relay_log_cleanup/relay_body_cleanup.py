"""CL830: the CL812 S06 ledger relay (2026-11-30/12-01) left full payload bodies in two SSH-log trees.
plan:   select, verify each body against the digest its wrapper recorded, keep everything except the payload line(s)
        in manifest.jsonl (one row per body, written once per body; resumable).
delete: for rows already in manifest.jsonl, re-hash the file; remove only the body file when the hash still equals
        the manifest value. Directories, meta.json, stderr.txt and the other body file are never touched
        (the wrappers number new entries by counting directories).
usage: python3 relay_body_cleanup.py plan|delete [max_seconds]"""
import hashlib, json, os, re, sys, time
from pathlib import Path

T5 = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
TREES = [('ssh_log_request', T5 / 'cl131_post_seed2_tools/phase_b/ssh_log', 'request.txt', 'request_sha256'),
         ('ssh142_log_stdout', T5 / 'cl471_wayformer_training/remote/ssh142_log', 'stdout.txt', 'stdout_sha256')]
MIN = 10_000_000
MARK = b'cl812_s06_rehearsal_01'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def candidates():
    for kind, root, name, key in TREES:
        for d in sorted(root.iterdir()):
            f = d / name
            if d.is_dir() and f.is_file() and f.stat().st_size >= MIN:
                yield kind, d, f, key


def stub(kind, d, raw):
    if kind == 'ssh_log_request':
        if MARK not in raw[:4000]:
            return None
        lines = raw.split(b'\n')
        keep = [l if not l.startswith(b"t='") else b"t=<payload omitted: %d bytes sha256 %s>" % (len(l), sha(l).encode())
                for l in lines]
        if sum(l.startswith(b"t='") for l in lines) != 1:
            return None
    else:
        req = (d / 'request.txt').read_bytes()
        if b'CL812' not in req[:400] or b"'op': 'read'" not in req[:400]:
            return None
        lines = raw.split(b'\n')
        keep = [l if not l.startswith(b'DATA ') else b'DATA <payload omitted: %d bytes sha256 %s>' % (len(l), sha(l).encode())
                for l in lines]
        if sum(l.startswith(b'DATA ') for l in lines) != 1:
            return None
    return b'\n'.join(keep).decode('utf-8', 'replace')


def main():
    mode = sys.argv[1]
    limit = float(sys.argv[2]) if len(sys.argv) > 2 else 150
    t0 = time.monotonic()
    man = OUT / 'manifest.jsonl'
    done = {}
    if man.exists():
        for line in man.read_text(encoding='utf-8').splitlines():
            r = json.loads(line); done[r['path']] = r
    if mode == 'plan':
        skipped = OUT / 'skipped.jsonl'
        seen = set()
        if skipped.exists():
            seen = {json.loads(l)['path'] for l in skipped.read_text(encoding='utf-8').splitlines()}
        for kind, d, f, key in candidates():
            rel = str(f.relative_to(T5))
            if rel in done or rel in seen:
                continue
            if time.monotonic() - t0 > limit:
                print('PLAN_PAUSED'); break
            raw = f.read_bytes()
            meta = json.loads((d / 'meta.json').read_text(encoding='utf-8'))
            s = stub(kind, d, raw)
            recorded = meta.get(key)
            match = sha(raw) == recorded or sha(raw.replace(b'\r\n', b'\n')) == recorded
            row = dict(path=rel, kind=kind, bytes=len(raw), sha256=sha(raw), wrapper_digest=recorded, digest_match=match,
                       meta=meta, kept_text=s)
            target = man if (s is not None and match) else skipped
            with open(target, 'a', encoding='utf-8') as out:
                out.write(json.dumps(row, ensure_ascii=False) + '\n')
        else:
            print('PLAN_COMPLETE')
    elif mode == 'delete':
        log = OUT / 'deleted.jsonl'
        gone = set()
        if log.exists():
            gone = {json.loads(l)['path'] for l in log.read_text(encoding='utf-8').splitlines()}
        for rel, r in done.items():
            if rel in gone:
                continue
            if time.monotonic() - t0 > limit:
                print('DELETE_PAUSED'); break
            f = T5 / rel
            if sha(f.read_bytes()) != r['sha256']:
                raise SystemExit('STOP: changed since plan: ' + rel)
            os.remove(f)
            with open(log, 'a', encoding='utf-8') as out:
                out.write(json.dumps(dict(path=rel, bytes=r['bytes'], sha256=r['sha256'],
                                          removed=time.strftime('%Y-%m-%dT%H:%M:%S%z'))) + '\n')
        else:
            print('DELETE_COMPLETE')
    for p in ('manifest.jsonl', 'skipped.jsonl', 'deleted.jsonl'):
        q = OUT / p
        n = len(q.read_text(encoding='utf-8').splitlines()) if q.exists() else 0
        print(p, n)


if __name__ == '__main__':
    main()
