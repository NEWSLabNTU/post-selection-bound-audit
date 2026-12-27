"""Largest single database of the 96 shards with the landed displacement as float64, with the measured layout factor of outputs/NUMBERS_STOP_01 (cl1187_landed_f4)."""
import json, re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; T = H.parents[1] / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'; nl = {r['window_id']: (len(r['roster']) - 1, len(r['outside'])) for r in map(json.loads, T.read_text().splitlines())}
f = float(re.search(r' factor ([\d.]+) ', (H.parent / 'cl1187_landed_f4/outputs/NUMBERS_STOP_01.txt').read_text()).group(1)); tot, big = [], 0
for p in sorted((H / 'shards').glob('t[0-9][0-9].txt')):
    w = [nl[x] for x in p.read_text().split()]; a = [sum(n * L * (2928 + 344) for n, L in w), sum(n * L * (2928 + n * 344) for n, L in w)] + 2 * [sum((1 + n + n * L) * 2928 + (n + L) * 344 for n, L in w)]; tot.append(sum(a) * f); big = max(big, max(a) * f)
assert len(tot) == 96; print(f'96 shards GB mean {sum(tot) / 96e9:.2f} largest {max(tot) / 1e9:.2f} four_largest {sum(sorted(tot)[-4:]) / 1e9:.2f} ; largest single database {big / 2 ** 30:.2f} GiB of 1 GiB')
