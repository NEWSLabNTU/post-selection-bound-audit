"""Forwards of the four positive arms for each of the 22 affected windows of the 0.1 m subset, smallest first (to choose the card trial's second window)."""
import ast, json, re
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; T = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'; nl = {r['window_id']: (len(r['roster']) - 1, len(r['outside'])) for r in map(json.loads, T.read_text().splitlines())}
arms = ast.literal_eval(re.search(r'^subset windows with any 22 arms (\{.*\})', (CP / 'n0_entry/records/cl1187_landed_scan_02').read_text(encoding='utf-8'), re.M).group(1)); f = lambda n, L: 2 * n * L + 2 * (1 + n + n * L)
for w in sorted({w for v in arms.values() for w in v}, key=lambda w: f(*nl[w]))[:8] + ['8d3dcbce25f90722', '10e34d551cfc8165']: print(w, 'slots', nl[w][0], 'draws each', nl[w][1], 'forwards', f(*nl[w]), [a for a, v in arms.items() if w in v])
