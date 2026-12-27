"""ledger_4090_r3.py = ledger_4090_r2.py (6bcf1ea2) plus the job kind 'noise'.  Nothing else changes; formal and certificate ledgers keep using r2.
usage: python -B build_r3.py"""
import difflib
import hashlib
import sys
from pathlib import Path

H = Path(__file__).resolve().parent.parent
src = (H.parent / 'eval_4090_production_20261212/tools/ledger_4090_r2.py').read_bytes()
if hashlib.sha256(src).hexdigest() != '6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e':
    sys.exit('r2 bytes differ')
old = new = src.decode('utf-8')
for a, b in [
    ("job['kind'] not in ('ledger', 'originals', 'future')", "job['kind'] not in ('ledger', 'originals', 'future', 'noise')"),
    ("    if job['purpose'] == 'production':\n        rel =",
     "    if job['kind'] == 'noise' and (job['method'] not in ('N1', 'N1b', 'N2') or job['amplitude_index'] not in range(2 if job['method'] == 'N2' else 4) or job['batch'] != 128 or job['packing'] != 'formal'\n"
     "                                   or job['order'] != 'natural' or (job['purpose'] == 'production' and (job['zero'] or job['selection'] != 'all'))):\n"
     "        raise SystemExit('REFUSED: noise job differs from the registration')\n"
     "    if job['purpose'] == 'production':\n        rel ="),
    ("    chosen = rows if job['selection'] == 'all' else [rows[i] for i in job['selection']]\n    for r in chosen:\n        occ = r['n_slots'] - 1\n        r['n_actions'] = 1 + occ + occ * r['n_candidates']\n",
     "    chosen = rows if job['selection'] == 'all' else [rows[i] for i in job['selection']]\n    for r in chosen:\n        occ = r['n_slots'] - 1\n        r['n_actions'] = 1 + occ + occ * r['n_candidates']\n"
     "    if job['kind'] == 'noise':\n        import noise_rows\n        place = noise_rows.ordinals([r['window_id'] for r in rows])          # over all windows, whatever the selection\n"
     "        for r in chosen:\n            r['ordinal'] = place[r['window_id']]\n            r['n_actions'] = noise_rows.n_rows(job['method'], r['n_slots'] - 1, r['n_candidates'])\n"
     "        chosen = [r for r in chosen if r['n_actions']]\n"),
    ("        elif job['kind'] == 'originals':\n",
     "        elif job['kind'] == 'noise':\n            import noise_rows\n            out, side = noise_rows.noise_window(E, adapter, meta, arrays, job['method'], job['amplitude_index'], r['ordinal'], job['zero'], job['batch'])\n"
     "            if len(out['a_type']) != r['n_actions']:\n                raise ValueError('draw count')\n"
     "        elif job['kind'] == 'originals':\n"),
    ("        jwrite(out / 'HEADER.json', header)\n",
     "        if job['kind'] == 'noise':\n            import noise_rows\n            header['noise'] = {'method': job['method'], 'amplitude_index': job['amplitude_index'], 'zero': job['zero'], 'windows_numbered': job['windows_total'],\n"
     "                               'noise_rows_sha256': sha_file(noise_rows.__file__), 'cl286_forward_sha256': noise_rows.FROZEN_SHA}\n"
     "        jwrite(out / 'HEADER.json', header)\n"),
    ("r2: the per-process hash timing", "r3: kind noise (N1 | N1b | N2 at one registered amplitude, or zero for the registered zero-amplitude gates), rows from noise_rows.py.\nr2: the per-process hash timing"),
]:
    if new.count(a) != 1:
        sys.exit('count %d: %r' % (new.count(a), a[:80]))
    new = new.replace(a, b)
compile(new, 'r3', 'exec')
(H / 'pkg/ledger_4090_r3.py').write_bytes(new.encode('utf-8'))
(H / 'records/DIFF_r3_vs_r2.diff').write_bytes(''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'r2', 'r3', n=1)).encode('utf-8'))
print(hashlib.sha256(new.encode('utf-8')).hexdigest(), 'ledger_4090_r3.py')
