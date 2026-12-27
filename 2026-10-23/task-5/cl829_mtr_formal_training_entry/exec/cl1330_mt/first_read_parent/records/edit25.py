"""Sixth look (19:05): the last corners of the hand-over after a death. The digest of a journal that is gone is taken from the header of its
product record. A STATE that is damaged, or that contradicts a file and its own log line, is passed over by name and an earlier one is
used; a damaged log line is passed over. Where a second stage died before its first state, the stage folder that holds more of the
same records is taken. The parent says which folders to look at when one is not there. The process that holds the labels is not changed.
Usage: edit25.py <folder with code/>"""
import sys
from pathlib import Path

R = Path(sys.argv[1]) / 'code'


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print('changed', name)


change('seed41.py',
 ("""whole. Where something is open there, or damaged, or without its log line, or
the acceptance refuses,""", """whole. Where something is open there, or damaged, or without its log line, or
a STATE had to be passed over, or the acceptance refuses,"""),
 ("""A line cut off by the death or by a full disk is passed over.\"\"\"""", """A line cut off by the death or by a full disk, or damaged, is passed over.\"\"\""""),
 ("""            try:
                yield json.loads(line)
            except ValueError:
                pass
""", """            try:
                e = json.loads(line)
                if named(e['arm']) and (e['event'] == 'sealed' and digest(e['sha256']) or e['event'] == 'failed' and type(e['kind']) is str):
                    yield e
            except (ValueError, KeyError, TypeError):
                pass
"""),
 ("of one sealed record; nothing larger than 1 MB is held. (None, None)", "of one sealed record, read in pieces of 1 MB. (None, None)"),
 ("""def last_state(r, seed):
    \"\"\"(state, number). The last one on disk if it still tells what is there; otherwise the next one, made from the files: the store gives a
    file its own name only after it was read back whole. A record keeps the digest the last state or its log line gave it: a file that does
    not have it, or is gone, is named in 'changed'. A file without a line is named in 'unlogged'. Only F_product has to be whole.\"\"\"
""", """KEYS = {'seed', 'index', 'receipts', 'failure', 'record_error', 'unrecorded', 'item12'}


def last_state(r, seed):
    \"\"\"(state, number). The last one on disk if it still tells what is there; otherwise the next one, made from the files: the store gives a
    file its own name only after it was read back whole. A record keeps the digest the last state or its log line gave it, a journal the one
    in the header of its product: a file that does not have it, or is gone, is named in 'changed'. A file without a line is named in
    'unlogged', a STATE that is damaged or contradicts a file and its line in 'passed_over'. Only F_product has to be whole.\"\"\"
"""),
 ("""    x = read_json(states[-1]) if states else None
    number = lambda""", """    index = read_json(r.path('PRELABEL', seed))['index']
    number = lambda"""),
 ("""    for i, where in enumerate(stages):
        folders, at = [where] + (later if i == 0 else []), {}
        for p in (p for f in folders for p in sorted(f.iterdir()) if named(p.name)):
            need(p.name not in at, 'records_changed')
            at[p.name] = p
        if staged.kept(at, 'F_product'):
            break
    else:
        raise Refused('spare_disk_absent' if away else 'nothing_to_close')
    seen = {arm: first_line(p) for arm, p in at.items()}
    got, changed = dict(x['handed']['receipts']) if x else {}, []
    for arm, (_, h) in seen.items():
        pins = [got[arm]] if arm in got else logged.get(arm, [h])
""", """    found = []
    for i, where in enumerate(stages):
        folders, at = [where] + (later if i == 0 else []), {}
        for p in (p for f in folders for p in sorted(f.iterdir()) if named(p.name)):
            need(p.name not in at, 'records_changed')
            at[p.name] = p
        if staged.kept(at, 'F_product'):
            found.append((folders, {arm: first_line(p) for arm, p in at.items()}))
    need(found, 'spare_disk_absent' if away else 'nothing_to_close')

    def fit(path):                                       # (state, its folders, what lies there)
        try:
            x = read_json(path)
            h = x['handed']
            right = (x['release'], x['seed'], h['seed'], h['index']) == (r.rel.sha, seed, seed, index) and KEYS <= set(h) and type(x['open']) is list and 'unannotated' in x
            f, s = [y for y in found if str(y[0][0]) == x['folders'][0]][0]
            against = [a for a, d in h['receipts'].items() if a in s and s[a][1] != d and s[a][1] in logged.get(a, [])]
            return (x, f, s) if right and not against and all(digest(d) for d in h['receipts'].values()) else None
        except (OSError, Refused, KeyError, TypeError, AttributeError, IndexError):
            return None
    over = []
    for p in reversed(states):
        y = fit(p)
        if y:
            x, folders, seen = y
            break
        over.append(p.name)
    else:
        x, (folders, seen) = None, found[0]
        for f, s in found[1:]:                           # a stage given again that died early: the one before may hold more of the same
            if len(s) > len(seen) and all(s[staged.kept(s, a)] == seen[staged.kept(seen, a)] for a in ('F', 'F_product') if staged.kept(s, a) and staged.kept(seen, a)):
                folders, seen = f, s
    got, changed = dict(x['handed']['receipts']) if x else {}, []
    for arm, (_, h) in seen.items():
        pins = [got[arm]] if arm in got else logged.get(arm, [h])
"""),
 ("""        return None if a is None or a in changed else json.loads(seen[a][0])
""", """        return None if a is None or a in changed else json.loads(seen[a][0])
    for arm in 'FC':                                     # the product was made from this journal and no other
        pin = (head(arm + '_product') or {}).get('source')
        if pin:
            got[arm] = pin
            changed = sorted(set(changed) - {arm} | ({arm} if seen.get(arm, (None, None))[1] != pin else set()))
"""),
 ("    if x and x['handed']['receipts'] == got and", "    if x and not over and x['handed']['receipts'] == got and"),
 ("    base = x['handed'] if x else dict(seed=seed, index=read_json(r.path('PRELABEL', seed))['index'], record_error",
  "    base = x['handed'] if x else dict(seed=seed, index=index, record_error"),
 ("""changed=changed, spare=spare,
""", """changed=changed, spare=spare,
                passed_over=sorted(over + (x.get('passed_over', []) if x else [])),
"""),
 ("for a in ('open', 'changed', 'unlogged') if x.get(a)}", "for a in ('open', 'changed', 'unlogged', 'passed_over') if x.get(a)}"),
)
change('parent41.py',
 ("""        c.say(step='parent', state='refused', **c.fault(e))
""", """        c.say(step='parent', state='refused', **c.fault(e), **(dict(look='the folder above root, and spare_root: is the disk there? If the spare disk is lost for good, make an '
              'empty folder of your own, mode 0700, at spare_root and give the line again') if str(e) in ('folder_absent', 'folder_rights', 'folder') else {}))
"""),
)
