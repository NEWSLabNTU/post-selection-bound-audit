"""Join the part results of the cause run into one file for judge_float64_r2.py.  CPU, label-free.   usage: python -B merge_cause.py DIR
Refused (exit 5) unless every part of ORDER.txt has its result, made by the one program and from the listed part file, and the tested rows and their
listed marks are exactly those of PLAN.json.  Nothing is judged here; facts about the actions that change Top-1 are printed."""
import hashlib
import json
import sys
from pathlib import Path

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(d):
    d = Path(d)
    plan = json.loads((d / 'PLAN.json').read_text(encoding='utf-8'))
    order = [x.split() for x in (d / 'ORDER.txt').read_text(encoding='utf-8').splitlines()]
    if [' '.join(x) for x in order] != plan['parts']:
        raise SystemExit('REFUSED: ORDER differs from the plan')
    rows, programs = [], set()
    for name, want, *_ in order:
        r = json.loads((d / ('DIAG64_%s.json' % name)).read_text(encoding='utf-8'))
        if r['profile_sha256'] != want or sha(d / (name + '.json')) != want or r['labels_read']:
            raise SystemExit('REFUSED: part ' + name)
        programs.add((r['program_sha256'], r['job_sha256'], r['second_job_sha256'], json.dumps(r['flags'], sort_keys=True)))
        rows += r['actions']
    key = lambda r: (r['window'], r['row'])
    got = {key(r): r for r in rows}
    exp = {key(r): x for x, k in ((True, 'over'), (False, 'near')) for r in plan[k]}
    if len(programs) != 1 or len(rows) != len(got) or {k: r['listed_over'] for k, r in got.items()} != exp or len(exp) != plan['listed'] + plan['companions']:
        print('ROWS DIFFER from the plan: %d results, %d planned, %d programs' % (len(rows), len(exp), len(programs)))
        return 5
    gap = {key(r): r['gap_mm'] for k in ('over', 'near') for r in plan[k]}
    off = max(abs(got[k]['gap32_mm'] - g) for k, g in gap.items())
    p, = programs
    with open(d / 'DIAG64_FULL.json', 'x', encoding='utf-8') as f:
        f.write(json.dumps({'plan_sha256': sha(d / 'PLAN.json'), 'parts': len(order), 'program_sha256': p[0], 'job_sha256': p[1], 'second_job_sha256': p[2], 'flags': json.loads(p[3]), 'labels_read': False, 'actions': rows}, sort_keys=True, indent=1) + '\n')
    print('MERGED %d actions of %d parts, listed %d, companions %d; recomputed gap against the stored ledgers differs by at most %.3g mm' % (len(rows), len(order), plan['listed'], plan['companions'], off))
    comp = sorted(r['gap32_mm'] for r in rows if not r['listed_over'])
    print('FACT companions: %d above 0.1 mm, largest %.4f mm, with a changed selection %d' % (sum(x > .1 for x in comp), comp[-1], sum(r['changed32'] > 0 for r in rows if not r['listed_over'])))
    for z in plan['changed']:
        r = got[z['window'], z['row']]
        print('CHANGED_TOP1 ' + json.dumps({k: r[k] for k in ('window', 'row', 'listed_over', 'A_is_stored', 'B_is_stored', 'gap32_mm', 'gap64_mm', 'changed32', 'changed64', 'prob_gap64', 'same_top1_64')}, sort_keys=True))
    print('SHA256', sha(d / 'DIAG64_FULL.json'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
