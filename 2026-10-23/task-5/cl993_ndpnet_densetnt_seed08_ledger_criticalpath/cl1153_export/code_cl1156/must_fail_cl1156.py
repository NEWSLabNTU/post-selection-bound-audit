"""CL1156: the pass case and every required failure, with small made-up files, through copy_verified.py itself. Runs on 241 under <work>/test.
Usage: python3 -B must_fail_cl1156.py <folder, new> . Deletes nothing. Case T4 ends one copy process that this script itself started."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parent; T = Path(sys.argv[1]); T.mkdir(parents=True); PROG = H / 'copy_verified.py'; failed = 0; SEEDS = [1, 2]; ROWS = 4096
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
PARTS = ('first30.bin', 'windows.jsonl', 'manifest.json', 'source_receipt.json', 'verify.json')


def made(d):
    """A source folder as the export leaves it: <ROWS> x 2933 bytes of random data per seed and its four lists."""
    d.mkdir(parents=True)
    for s in SEEDS:
        b = os.urandom(ROWS * 2933); w = os.urandom(5000); n = f'densetnt_{s}'
        (d / f'{n}_first30.bin').write_bytes(b); (d / f'{n}_windows.jsonl').write_bytes(w); (d / f'{n}_source_receipt.json').write_text('{}')
        (d / f'{n}_manifest.json').write_text(json.dumps(dict(stream_sha256=hashlib.sha256(b).hexdigest(), windows_index=dict(sha256=hashlib.sha256(w).hexdigest()))))
        (d / f'{n}_verify.json').write_text(json.dumps(dict(differences=0, rows=ROWS, file_bytes=len(b), file_sha256=hashlib.sha256(b).hexdigest())))


def case(name, **extra):
    r = T / name; made(r / 'src'); cfg = dict(source=str(r / 'src'), relay=str(r / 'share'), landing=str(r / 'land'), receipts=str(r / 'receipts'), rows=ROWS, seeds=SEEDS, floor_bytes=460_000_000_000, wait_seconds=1)
    cfg.update(extra); (r / 'config.json').write_text(json.dumps(cfg)); return r


def run(r, mode, *a):
    p = subprocess.run([sys.executable, '-B', str(PROG), mode, str(r / 'config.json'), *a], capture_output=True, text=True); print('   ', mode, *a, 'exit', p.returncode, '|', (p.stdout.strip().splitlines() or [p.stderr[-300:]])[-1][:230]); return p.returncode


def expect(name, got, want):
    global failed; ok = got == want; failed += not ok; print('PASS' if ok else 'FAIL', name, '| observed', got, '| expected', want, flush=True)


def recfg(r, **kw):
    c = json.loads((r / 'config.json').read_text()); c.update(kw); (r / 'config.json').write_text(json.dumps(c))


mark = lambda r: (r / 'land/LANDED_CL1156.json').exists()


def flip(p, k):
    """One bit of byte k changed; the file keeps its time, so only a digest can tell."""
    st = os.stat(p); os.chmod(p, 0o644); b = bytearray(Path(p).read_bytes()); b[k] ^= 1; Path(p).write_bytes(b); os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))


big = 'densetnt_1_first30.bin'
r = case('T0'); expect('T0 unchanged files: relay, land, check, finalize; marker written', ([run(r, m) for m in ('relay', 'land', 'check', 'finalize')], mark(r)), ([0, 0, 0, 0], True))
expect('T0 every landed file equals its source', all(sha(r / 'src' / f'densetnt_{s}_{p}') == sha(r / 'land' / f'densetnt_{s}_{p}') for s in SEEDS for p in PARTS), True)
flip(r / 'land' / big, 777); expect('T1 X-1 one byte of a landed file changed: check reports it', run(r, 'check'), 7)
r = case('T1b'); run(r, 'relay'); flip(r / 'share' / big, 777); expect('T1b X-1 one byte changed on the share: landing stops, no finished file, no receipt, no marker', (run(r, 'land'), (r / 'land' / big).exists(), (r / 'receipts' / f'{big}.landed.json').exists(), run(r, 'finalize'), mark(r)), (6, False, False, 7, False))
r = case('T2'); run(r, 'relay'); recfg(r, test_free_bytes=459_999_999_999); expect('T2 X-2 reading one byte below the floor: nothing written', (run(r, 'land'), (r / 'land').exists()), (4, False))
r = case('T2b'); run(r, 'relay'); recfg(r, test_free_bytes=460_000_000_000); expect('T2b X-2 reading at the floor: written', run(r, 'land'), 0)
r = case('T3'); run(r, 'relay'); (r / 'land').mkdir(); (r / 'land' / big).write_bytes(b'x' * (ROWS * 2933)); a = sha(r / 'land' / big)
expect('T3 X-3 another file of the same name and size: stops, left as it was, no marker', (run(r, 'land'), sha(r / 'land' / big) == a, run(r, 'finalize'), mark(r)), (5, True, 7, False))
r = case('T3a'); run(r, 'relay'); (r / 'land').mkdir(); (r / 'land' / big).write_bytes((r / 'src' / big).read_bytes()); expect('T3a X-3 the same bytes already there: accepted', (run(r, 'land'), run(r, 'finalize'), mark(r)), (0, 0, True))
r = case('T4'); run(r, 'relay'); recfg(r, test_sleep=1.5); p = subprocess.Popen([sys.executable, '-B', str(PROG), 'land', str(r / 'config.json'), '1'], stdout=subprocess.DEVNULL); part = r / 'land' / (big + '.part')
for _ in range(100):
    if part.exists() and part.stat().st_size > 0: break
    time.sleep(0.1)
p.kill(); p.wait(); had = part.stat().st_size; recfg(r, test_sleep=0); ok = run(r, 'land'); rc = json.loads((r / 'receipts' / f'{big}.landed.json').read_text())
expect('T4 X-4 own copy process ended midway, then run again: continued, digest equal', (0 < had < ROWS * 2933, ok, rc['resumed_from'] == had, sha(r / 'land' / big) == sha(r / 'src' / big), run(r, 'finalize')), (True, 0, True, True, 0))
r = case('T4b'); run(r, 'relay'); (r / 'land').mkdir(); (r / 'land' / (big + '.part')).write_bytes(b'x' * 1000); expect('T4b X-4 a .part that is not the beginning of the source: stops', run(r, 'land'), 6)
r = case('T5'); run(r, 'relay'); run(r, 'land', '1'); expect('T5 X-5 one seed not landed: no marker', (run(r, 'finalize'), mark(r)), (7, False))
r = case('T6'); v = json.loads((r / 'src/densetnt_1_verify.json').read_text()); v['differences'] = 1; (r / 'src/densetnt_1_verify.json').write_text(json.dumps(v)); expect('T6 a seed that failed its verification is not sent, the other is', (run(r, 'relay'), (r / 'share' / big).exists(), (r / 'share/densetnt_2_first30.bin').exists()), (3, False, True))
r = case('T7'); expect('T7 relay never arrives: the wait ends', run(r, 'land'), 8)
print('RESULT', 'PASS' if not failed else 'FAIL', 'cases failed', failed); sys.exit(1 if failed else 0)
