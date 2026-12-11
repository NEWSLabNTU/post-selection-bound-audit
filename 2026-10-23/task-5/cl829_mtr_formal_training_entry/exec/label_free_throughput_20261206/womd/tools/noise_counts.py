"""Per-seed noise input counts N_i from a fetched POPULATION.jsonl (tooling for the report; PC).

cl275 registration, per seed: N1 at 4 amplitudes and N1b at 4 amplitudes, each 31*L tries per window (MTR K=31); N2 at
2 amplitudes, each the full ledger of the window (line 108 of the registration). Prints the sums, the formal action total,
and the difference from the documentary 36,420,498 noise inputs per seed (dispatch line 61), plus the per-window
consistency n1_tries == 31*L_mtr and n_actions == 1 + (n_valid-1) + 31*L_mtr.

usage: python -B noise_counts.py POPULATION.jsonl OUT_RECORD
"""
import json
import sys
from pathlib import Path

K = 31
DOC_NOISE = 36420498
DOC_FORMAL = 3150786


def main():
    pop = [json.loads(line) for line in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines() if line.strip()]
    out = Path(sys.argv[2])
    if out.exists():
        raise SystemExit('record exists')
    failed = [p for p in pop if 'failure' in p]
    ok = [p for p in pop if 'failure' not in p]
    bad_tries = sum(1 for p in ok if p['n1_tries'] != K * p['L_mtr'])
    bad_actions = sum(1 for p in ok if p['n_actions'] != 1 + (p['mtr_n_valid'] - 1) + K * p['L_mtr'])
    tries = sum(p['n1_tries'] for p in ok)
    ledger = sum(p['n_actions'] for p in ok)
    n1, n1b, n2 = 4 * tries, 4 * tries, 2 * ledger
    total = n1 + n1b + n2
    lines = [
        'windows %d matched %d failed %d' % (len(pop), len(ok), len(failed)),
        'per-window n1_tries != 31*L_mtr: %d; n_actions formula mismatches: %d' % (bad_tries, bad_actions),
        'windows with candidates (L_mtr > 0): %d; sum L_mtr %d' % (sum(1 for p in ok if p['L_mtr'] > 0), sum(p['L_mtr'] for p in ok)),
        'formal ledger actions %d (documentary %d, difference %d)' % (ledger, DOC_FORMAL, ledger - DOC_FORMAL),
        'sum 31*L tries %d' % tries,
        'N1 = 4 x %d = %d' % (tries, n1),
        'N1b = 4 x %d = %d' % (tries, n1b),
        'N2 = 2 x %d = %d' % (ledger, n2),
        'noise total %d (documentary %d, difference %d)' % (total, DOC_NOISE, total - DOC_NOISE),
    ]
    text = '\n'.join(lines) + '\n'
    out.write_text(text, encoding='utf-8')
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
