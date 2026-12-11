"""CL436: check every evidence item the review of the stop-report preview (dev33 STOP at dev32_done) returned (findings
and verdicts) against its file. Written before the review's output was seen. Derived from s45; changed: the scope is read from
s53 and no package directory is in scope.

usage: s54_review_evidence.py JOURNAL_OR_TASK_OUTPUT
usage: s45_review_evidence.py JOURNAL_OR_TASK_OUTPUT

For every evidence item {file, line, text}: the file must be one of the scope's named files or inside s12/stage/dev33
(the list is read from the source of s53, not retyped); it must exist; the line must be inside it; the text must be a
substring of that line. Classes: MATCH, MATCH_WS (only after collapsing whitespace), NO_MATCH, BAD_LINE, NO_FILE,
OUT_OF_SCOPE.
This classifies the agents' evidence; it judges no deliverable. A finding is used in a draft only if every one of its
evidence items is MATCH or MATCH_WS and its conclusion is re-derived by a further saved script. No overall pass/fail.
"""
import collections
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
src =(S / 'check/s53_workflow_scope.py').read_text(encoding='utf-8')
FILES = eval(re.search(r'^FILES = (\(.*?\n\))', src, re.M | re.S).group(1), {'I': 'cl436_womd_reader_implementation/'})
named = {str((R.parent / f).resolve()).lower() for f in FILES}
pkg = '<no package directory in this scope>'


def load(p):
    import json
    raw = p.read_bytes()
    try:
        doc = json.loads(raw.decode('utf-8'))
        res = doc.get('result', doc) if isinstance(doc, dict) else doc
        return json.loads(res) if isinstance(res, str) else res
    except ValueError:
        pass
    found = None
    for line in raw.decode('utf-8').splitlines():
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        stack = [rec]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                if isinstance(x.get('results'), list) and x['results'] and 'key' in x['results'][0]:
                    found = x
                stack.extend(x.values())
            elif isinstance(x, list):
                stack.extend(x)
    return found


def resolve(f):
    p = pathlib.Path(f.replace('/', '\\') if re.match(r'^[A-Za-z]:', f) else f)
    if not p.is_absolute():
        for base in (S / 'stage/dev33', R, S):
            if (base / f).is_file():
                return (base / f).resolve()
        return None
    return p.resolve()


def classify(e):
    p = resolve(e['file'])
    if p is None or not p.is_file():
        return 'NO_FILE'
    s = str(p).lower()
    if not (s in named or s.startswith(pkg + '\\') or s.startswith(pkg + '/')):
        return 'OUT_OF_SCOPE'
    body = p.read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n').split('\n')
    k = e['line']
    if not (1 <= k <= len(body)):
        return 'BAD_LINE'
    t = e['text'].strip()
    if t and t in body[k - 1]:
        return 'MATCH'
    ws = lambda x: re.sub(r'\s+', ' ', x).strip()
    if ws(t) and ws(t) in ws(body[k - 1]):
        return 'MATCH_WS'
    return 'NO_MATCH'


res = load(pathlib.Path(sys.argv[1]))
total = collections.Counter()
for one in res['results']:
    key, rv, vf = one['key'], one.get('review'), one.get('verify')
    verdict = {v['index']: v for v in (vf or {}).get('verdicts', [])}
    for i, f in enumerate((rv or {}).get('findings', [])):
        cls = [classify(e) for e in f['evidence']]
        v = verdict.get(i)
        vcls = [classify(e) for e in v['evidence']] if v else []
        total.update(cls + vcls)
        allok = all(c in ('MATCH', 'MATCH_WS') for c in cls + vcls) and bool(cls)
        print('%s%02d | %-12s | verdict %-9s | evidence %s | verifier evidence %s | all matched %s' % (
            key, i, f['severity'], v['verdict'] if v else '-', dict(collections.Counter(cls)),
            dict(collections.Counter(vcls)), allok))
        for e, c in zip(f['evidence'] + (v['evidence'] if v else []), cls + vcls):
            if c not in ('MATCH', 'MATCH_WS'):
                print('    %s | %s:%s | %r' % (c, e['file'], e['line'], e['text'][:100]))
print('## evidence items by class', dict(sorted(total.items())))
