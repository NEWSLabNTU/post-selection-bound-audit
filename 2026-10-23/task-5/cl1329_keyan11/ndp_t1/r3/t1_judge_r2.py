"""Acceptance rule for the NDPNet T1 joint projection, version r2 (research 11, 2026-12-23, ndp_t1/r3).

judge(joint) is copied unchanged from ndp_t1/t1_judge.py (supplement SUPP_FIRST_READ_FIELDS section A2, second row):
a failed or incomplete joint projection fails acceptance and is reported on its own line.

New in r2 (owner message 2026-12-23, ORDER_OWNER_T1_DRAFTS_20261223.md item 1): flag_counts(out) reports, per seed and
per prior view, how many windows of the restricted private rows (<out>/<seed>/actions.jsonl, written by main.private)
lack the per-window flags that entry r3's flags31 writes (N6_abstain, S_eligible).  A field is missing when its key is
absent or its value is None (flags31 writes None for every row of a view whose flags it could not make); a value that
is present but not a bool is counted apart as bad.  A row that does not parse counts as missing in every view and is
also counted as unreadable.  Only counts are printed: no window id, no value.  The counts never change the result:
the flags are a supplement, and the result line and exit code follow judge() only.

It opens the private rows, so it runs on the restricted side, under the account that owns the T1 output.

usage: python3 -I -B t1_judge_r2.py <T1 output folder>
Output: JOINT PROJECTION lines, then one FLAGS line per seed and view, last line RESULT: PASS|FAIL; exit 0|1.
"""
import json
import sys
from pathlib import Path

SEEDS = (20261006, 20261007, 20261008)
VIEWS = ('F0-29', 'F0-36-weight6')
FIELDS = ('N6_abstain', 'S_eligible')


def judge(joint):
    lines = []
    ext = joint.get('extension') if isinstance(joint, dict) else None
    proj = ext.get('projection') if isinstance(ext, dict) else None
    if not isinstance(proj, dict):
        return False, ['JOINT PROJECTION: missing from joint.json']
    status = proj.get('status')
    if status != 'complete':
        f = proj.get('failure') if isinstance(proj.get('failure'), dict) else {}
        lines.append('JOINT PROJECTION: %s (stage %s, category %s)' % (status, f.get('stage'), f.get('category')))
        return False, lines
    site = proj.get('site') if isinstance(proj.get('site'), dict) else {}
    n = proj.get('n_passing')
    disclosure = proj.get('disclosure')
    ok = isinstance(disclosure, str) and bool(disclosure.strip())
    lines.append('JOINT PROJECTION: complete; passing %s; disclosure text %s' % (n, 'present' if ok else 'EMPTY'))
    if isinstance(n, int) and n >= 2:
        tier = site.get('tier')
        if tier is None:
            lines.append('JOINT PROJECTION: no reading tier (reason %r); reading text not applicable' % site.get('reason'))
        else:
            texts = all(isinstance(site.get(k), str) and site.get(k).strip()
                        for k in ('reading_text', 'sentence_B_clause'))
            lines.append('JOINT PROJECTION: tier present; reading text and sentence-B clause %s'
                         % ('present' if texts else 'MISSING'))
            ok = ok and texts
    return ok, lines


def flag_counts(out):
    """Returns (counts, lines).  counts[seed] is None when the seed has no private rows file."""
    out = Path(out)
    counts, lines = {}, []
    for seed in SEEDS:
        path = out / str(seed) / 'actions.jsonl'
        if not path.is_file():
            counts[seed] = None
            lines.append('FLAGS %d: no private rows file' % seed)
            continue
        rows = unreadable = 0
        c = {v: {f: dict(missing=0, bad=0) for f in FIELDS} for v in VIEWS}
        with open(path, 'rb') as fh:
            for raw in fh:
                if not raw.strip():
                    continue
                rows += 1
                try:
                    r = json.loads(raw)
                except ValueError:
                    unreadable += 1
                    r = None
                for v in VIEWS:
                    d = r.get(v) if isinstance(r, dict) else None
                    for f in FIELDS:
                        x = d.get(f) if isinstance(d, dict) else None
                        if x is None:
                            c[v][f]['missing'] += 1
                        elif type(x) is not bool:
                            c[v][f]['bad'] += 1
        counts[seed] = dict(rows=rows, unreadable=unreadable, views=c)
        for v in VIEWS:
            m6, ms = c[v]['N6_abstain']['missing'], c[v]['S_eligible']['missing']
            lines.append('FLAGS %d %s: rows %d; N6_abstain missing %d, bad %d; S_eligible missing %d, bad %d%s'
                         % (seed, v, rows, m6, c[v]['N6_abstain']['bad'], ms, c[v]['S_eligible']['bad'],
                            '; all missing' if rows > 0 and m6 == ms == rows else ''))
        if unreadable:
            lines.append('FLAGS %d: unreadable rows %d' % (seed, unreadable))
    return counts, lines


def main(out):
    out = Path(out)
    jp = out / 'joint.json'
    if jp.is_file():
        ok, lines = judge(json.loads(jp.read_bytes()))
    else:
        ok, lines = False, ['JOINT PROJECTION: joint.json missing']
    for line in lines:
        print(line)
    for line in flag_counts(out)[1]:
        print(line)
    print('RESULT:', 'PASS' if ok else 'FAIL', '(joint projection; flags reported, not judged)')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
