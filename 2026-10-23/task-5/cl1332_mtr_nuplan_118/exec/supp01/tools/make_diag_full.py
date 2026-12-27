"""Derive the cause programs of the full comparison from the two diagnosis programs named in supplement 01.  usage: python -B make_diag_full.py OUT_DIR
Every replaced text must occur exactly once; the unified difference to each source is written beside the result.  Changed, and nothing else:
 1. the profile names the companions row by row (PART file of plan_cause.py) instead of a fixed number per window;
 2. only windows with a tested action are gone through;
 3. the card and its evaluation config come from a check job of the same seed (seed 06 may run on GPU0); the other fields of that job must agree;
 4. seed 06 only: enough free memory instead of an empty card, as in the program of seed 07."""
import difflib
import hashlib
import sys
from pathlib import Path

X = Path(__file__).resolve().parents[2]
E = X.parents[1] / 'cl829_mtr_formal_training_entry/exec'
SRC = {'s07': (X / 's07_r1/tools/diag_float64_s07.py', '5c211f809f2731c842a9997c4357a8b458aea0aa56691c8ce909996a286b3a66'),
       's06': (E / 'eval_4090_production_20261212/tools/diag_float64_r3.py', '8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9')}
BOTH = [
    ('usage: python -B diag_float64_r3.py JOB.json JOB_SHA256 PROFILE.json PROFILE_SHA256 SECOND_JOB.json SECOND_SHA256 OUT.json FIXED_PER_WINDOW\n',
     'usage: python -B diag_full_SEED.py JOB.json JOB_SHA256 PART.json PART_SHA256 SECOND_JOB.json SECOND_SHA256 OUT.json CARD_JOB.json CARD_SHA256\n'
     'Derived by make_diag_full.py: PART names the listed actions and their companions, other windows are left out; the card and its config are those of CARD_JOB.\n'),
    ("    profile, cert_dir, out_path, fixed = json.loads(raw), Path(second['out']), Path(v[6]), int(v[7])\n",
     "    profile, cert_dir, out_path = json.loads(raw), Path(second['out']), Path(v[6])\n"
     "    card = L.load_job(v[7], v[8])\n"
     "    if any(card[k] != job[k] for k in ('seed', 'checkpoint_sha256', 'strict', 'lineage', 'entry_dir', 'build_module', 'tools_dir', 'r4_dir', 'gpu_name', 'mode', 'windows_jsonl_sha256')):\n"
     "        raise SystemExit('REFUSED: the card job differs in more than the card')\n"
     "    job = dict(job, **{k: card[k] for k in ('gpu_uuid', 'formal_config', 'formal_config_sha256')})\n"),
    ("    over = {}\n    for r in profile['over']:\n        over.setdefault(r['window'], set()).add(r['row'])\n",
     "    over, near = {}, {}\n    for r in profile['over']:\n        over.setdefault(r['window'], set()).add(r['row'])\n"
     "    for r in profile['companions']:\n        near.setdefault(r['window'], set()).add(r['row'])\n"
     "    tested = [r for r in L.window_list(job) if r['window_id'] in over or r['window_id'] in near]\n"
     "    if len(tested) != len(set(over) | set(near)):\n        raise SystemExit('REFUSED: a window of the part is not in the job')\n"),
    ('    for r in L.window_list(job):\n', '    for r in tested:\n'),
    ("        picked = sorted(over.get(r['window_id'], set()) | {k * n // fixed for k in range(fixed)})\n", "        picked = sorted(over.get(r['window_id'], set()) | near.get(r['window_id'], set()))\n"),
]
S06 = [('def main(v):\n', "def free_memory(job, need_mib):\n    import subprocess\n"
        "    q = subprocess.run(['nvidia-smi', '-i', job['gpu_uuid'], '--query-gpu=uuid,name,memory.free', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=30)\n"
        "    row = [s.strip() for s in q.stdout.strip().split(',')]\n"
        "    if q.returncode or len(row) != 3 or row[:2] != [job['gpu_uuid'], job['gpu_name']] or not row[2].isdecimal():\n        return False, 'card reading'\n"
        "    return int(row[2]) >= need_mib, 'free %s MiB' % row[2]\n\n\ndef main(v):\n"),
       ('    free, note = L.card_free(job)\n', '    free, note = free_memory(job, 14336)\n')]


def derive(seed):
    p, want = SRC[seed]
    b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != want:
        raise SystemExit('source digest ' + seed)
    s = old = b.decode('utf-8')
    for x, y in BOTH + (S06 if seed == 's06' else []):
        if s.count(x) != 1:
            raise SystemExit('%s: %d times %r' % (seed, s.count(x), x[:70]))
        s = s.replace(x, y)
    return s, ''.join(difflib.unified_diff(old.splitlines(True), s.splitlines(True), p.name, 'diag_full_%s.py' % seed, n=1))


if __name__ == '__main__':
    out = Path(sys.argv[1])
    for seed in SRC:
        s, d = derive(seed)
        compile(s, seed, 'exec')
        for name, t in (('diag_full_%s.py' % seed, s), ('DIFF_diag_full_%s.txt' % seed, d)):
            with open(out / name, 'x', encoding='utf-8', newline='\n') as f:
                f.write(t)
            print(hashlib.sha256((out / name).read_bytes()).hexdigest(), name)
