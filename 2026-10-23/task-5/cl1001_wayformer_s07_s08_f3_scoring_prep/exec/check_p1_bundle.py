"""CL1001 acceptance row P1 (static part): the seed-s bundle equals the 06 module set except seed constants.
Independent of build_seed_bundle*.py: re-reads the 06 sources (records/BUNDLE_SOURCES_06.json + records/generated_06),
the seed's DELIVERY and the final_checkpoint bytes, and judges the bundle directory.
usage: check_p1_bundle.py SEED BUNDLE_DIR
Checks (each prints observed / expected):
 1 same member set as 06 (plus candidate_manifest.json), nothing added or removed
 2 every changed line differs from its 06 line only by an allowed seed substitution
 3 no 06 seed constant left outside the allow-list
 4 candidate_manifest.json lists the bundle bytes
Self-test cases (always run): PASS = the bundle as given; FAIL-1 = one non-seed literal changed in preconditions.py
('pass' -> 'passed'); FAIL-2 = seed 06 checkpoint restored in score_mask_01/scoring_entries.py. Exit 0 only when the
real bundle passes and both mutants fail."""
import hashlib
import json
import re
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
REC = Path(__file__).resolve().parents[1] / 'records'
sha = lambda b: hashlib.sha256(b).hexdigest()
C06 = 'aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f'
F06 = '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95'
DELIVERY = {20261007: ('cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json', 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84'),
            20261008: ('cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json', 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4')}
# 06 constants allowed to remain, each with the reason (file, regex)
ALLOW = [('candidate_01/run_cl807.py', rb'20261006'),          # 06 CL807 runner; not imported, hashed only
         ('candidate_01/S03_INPUTS.json', rb'0010142df508'),    # formal_sha256 field, consumed by no module
         ('candidate_01/verify_pair.py', rb'20261006')]          # 07 only: the wrong-seed mutation value


def seed_values(seed):
    rel, want = DELIVERY[seed]
    raw = (T5 / rel).read_bytes()
    assert sha(raw) == want
    dl = json.loads(raw)
    ck_want = dl['artefacts']['final_checkpoint']['sha256']
    ck = [json.loads(l)['sha256'] for l in (REC / 'STEP1_142_RAW.txt').read_bytes().splitlines()
          if l.startswith(b'{"completed_epochs"') and ck_want in (sha(l), sha(l + b'\n'))]
    assert len(ck) == 1
    return ck[0], dl['artefacts']['formal_index']['sha256']


def load_06():
    src = json.loads((REC / 'BUNDLE_SOURCES_06.json').read_bytes())
    out = {}
    for name, row in src.items():
        p = Path(row['source']) if row['source'] else REC / 'generated_06' / name.split('/', 1)[1]
        b = p.read_bytes()
        assert sha(b) == row['expected'], name
        out[name] = b
    return out


def judge(seed, files, base):
    nn = str(seed)[-2:]
    ck, fo = seed_values(seed)
    subs = [(b'20261006', str(seed).encode()), (C06.encode(), ck.encode()), (F06.encode(), fo.encode()),
            (b'cl812_s06_rehearsal_01', f'cl812_s{nn}_rehearsal_01'.encode())]
    ok = True
    names = set(files) - {'candidate_01/candidate_manifest.json'}
    c1 = names == set(base)
    print(' 1 member set', 'observed', len(names), 'expected', len(base), 'PASS' if c1 else 'FAIL', sorted(names ^ set(base)))
    ok &= c1
    changed = 0
    for name in sorted(names & set(base)):
        a, b = base[name], files[name]
        if a == b:
            continue
        la, lb = a.split(b'\n'), b.split(b'\n')
        good = len(la) == len(lb)
        for x, y in zip(la, lb):
            if x == y:
                continue
            changed += 1
            allowed = {x}
            t = x
            for old, new in subs:
                t = t.replace(old, new)
            allowed.add(t)
            if seed == 20261007 and name == 'candidate_01/verify_pair.py':
                allowed.add(x.replace(b"('binding.seed',20261007)", b"('binding.seed',20261006)"))
            if y not in allowed:
                good = False
                print('   line not a seed substitution:', name, y[:120])
        print(' 2', name, 'PASS' if good else 'FAIL')
        ok &= good
    print(' 2 changed lines', changed)
    left = []
    pats = [rb'20261006', C06[:12].encode(), F06[:12].encode(), rb'cl812_s06_']
    for name in sorted(names):
        for pat in pats:
            for m in re.finditer(pat, files[name]):
                if not any(name == f and re.fullmatch(p, m.group()) and (f != 'candidate_01/verify_pair.py' or seed == 20261007) for f, p in ALLOW):
                    left.append((name, m.group().decode()))
    c3 = not left
    print(' 3 06 constants left outside allow-list', 'observed', left, 'expected []', 'PASS' if c3 else 'FAIL')
    ok &= c3
    man = json.loads(files['candidate_01/candidate_manifest.json'])
    want = {n.split('/', 1)[1]: sha(b) for n, b in files.items() if n.startswith('candidate_01/') and n != 'candidate_01/candidate_manifest.json'}
    c4 = man == want
    print(' 4 candidate_manifest.json', 'PASS' if c4 else 'FAIL')
    return ok and c4


def main():
    seed = int(sys.argv[1])
    bdir = Path(sys.argv[2])
    files = {str(p.relative_to(bdir)).replace('\\', '/'): p.read_bytes() for p in bdir.rglob('*')
             if p.is_file() and p.relative_to(bdir).parts[0] in ('candidate_01', 'score_mask_01')}
    base = load_06()
    print('CASE PASS real bundle', bdir)
    real = judge(seed, files, base)
    print('CASE FAIL-1 preconditions.py literal pass->passed')
    m1 = dict(files)
    m1['candidate_01/preconditions.py'] = m1['candidate_01/preconditions.py'].replace(b"(gate, 'pass', 'production', ws)", b"(gate, 'passed', 'production', ws)", 1)
    f1 = judge(seed, m1, base)
    print('CASE FAIL-2 06 checkpoint restored in score_mask_01/scoring_entries.py')
    m2 = dict(files)
    ck, _ = seed_values(seed)
    m2['score_mask_01/scoring_entries.py'] = m2['score_mask_01/scoring_entries.py'].replace(ck.encode(), C06.encode())
    f2 = judge(seed, m2, base)
    print('RESULT real', 'PASS' if real else 'FAIL', '| FAIL-1', 'caught' if not f1 else 'NOT CAUGHT', '| FAIL-2', 'caught' if not f2 else 'NOT CAUGHT')
    sys.exit(0 if real and not f1 and not f2 else 1)


if __name__ == '__main__':
    main()
