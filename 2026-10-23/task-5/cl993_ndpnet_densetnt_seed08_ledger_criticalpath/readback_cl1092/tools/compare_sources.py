"""CL1092 section 4, side evidence: DenseTNT library files used on 118 in CL1076 against the 133 preparation manifest. PC files only. Usage: python -B compare_sources.py <out txt (new)>"""
import json, sys
from pathlib import Path
CP = Path(__file__).resolve().parents[2]; PREP = CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133'
a = json.loads((PREP / 'manifest.txt').read_text(encoding='utf-8').splitlines()[0])['files']; b = json.loads((CP / 'dense_s0pre118/code/expected_01.json').read_text(encoding='utf-8'))['files']
pick = lambda d: {k: v for k, v in d.items() if k.startswith('sources/densetnt/formal/')}
a, b = pick(a), pick(b); out = [f'{"SAME" if a.get(k) == b.get(k) else "DIFF"} {k} 133 {a.get(k)} 118 {b.get(k)}' for k in sorted(set(a) | set(b))]
out.append(f'FILES {len(out)} SAME {sum(x.startswith("SAME") for x in out)} DIFF {sum(x.startswith("DIFF") for x in out)}'); Path(sys.argv[1]).open('xb').write(('\n'.join(out) + '\n').encode()); print('\n'.join(x[:200] for x in out))
