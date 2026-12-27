"""Every leaf of a good made-up release: dropped, null, empty, marked, retyped, or wrong but well-formed. What still passes is printed."""
import copy, json, sys, time, os
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41, release41
import common41 as c
from store41 import wire, sha, Refused
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
ME = Path(__file__).resolve().parent
parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
good, pin = issue41.issue(ME / 'fuzz', Q / 'code', parts)
doc = json.loads(good.read_bytes())
at = good.parent / 'M.json'


def ask(d):
    data = wire(d)
    at.write_bytes(data)
    try:
        c.release(at, sha(data))
        return 'PASSES'
    except Refused as e:
        return 'refused ' + str(e)
    except Exception as e:
        return 'refused by ' + type(e).__name__


t = time.time()
print('good', ask(doc), round(time.time() - t, 2), 's')


def leaves(x, p=()):
    if type(x) is dict:
        for k, v in x.items():
            yield p + (k,), True
            if type(v) in (dict, list):
                yield from leaves(v, p + (k,))
    elif type(x) is list:
        for k, v in enumerate(x):
            yield p + (k,), False
            if type(v) in (dict, list):
                yield from leaves(v, p + (k,))


def put(d, p, v):
    d = copy.deepcopy(d)
    x = d
    for k in p[:-1]:
        x = x[k]
    if v is put:
        del x[p[-1]]
    else:
        x[p[-1]] = v
    return d


def got(d, p):
    for k in p:
        d = d[k]
    return d


seen = {}
passes = []
all_ = [p for p, _ in leaves(doc)]
code = [p for p in all_ if p[0] == 'code' and len(p) > 1]
some = [p for p in all_ if p not in code[3:]]                # three code files stand for all of them
for p in some:
    v = got(doc, p)
    bad = dict(dropped=put, null=None, empty='', mark='TO_BE_FILLED', half='x TBD', angle='<x>', mark2='待填', true=True)
    if type(v) in (dict, list):
        bad.update(emptied=type(v)())
    if type(v) is str and len(v) == 64:
        bad.update(other_digest=sha(v.encode()), upper=v.upper(), zeros='0' * 64)
    elif type(v) is str:
        bad.update(changed=v + 'x', other='somewhere')
        if os.path.isabs(v):
            bad.update(outside='C:\\Windows' if os.path.isdir(v) else 'C:\\Windows\\win.ini', relative='a/b', dots=v + '\\..\\' + os.path.basename(v))
    elif type(v) in (int, float) and type(v) is not bool:
        bad.update(more=v + 1, text=str(v), minus=-1, asfloat=float(v), zero=0)
    if p[-1] != 'zz' and type(got(doc, p[:-1])) is dict:
        bad.update()
    for k, w in bad.items():
        a = ask(put(doc, p, w))
        seen[a] = seen.get(a, 0) + 1
        if a == 'PASSES':
            passes.append((k, p, w if w is not put else 'DROP'))
# one key too many, at every level
for p in [()] + [p for p in some if type(got(doc, p)) is dict]:
    d = copy.deepcopy(doc)
    got(d, p)['surplus'] = 'ab' * 32
    a = ask(d)
    seen[a] = seen.get(a, 0) + 1
    if a == 'PASSES':
        passes.append(('surplus key', p, ''))
print(sum(seen.values()), 'documents')
for k in sorted(seen):
    print('  %-32s %d' % (k, seen[k]))
print('PASSED THOUGH CHANGED', len(passes))
for x in passes:
    print('  ', x)
print(round(time.time() - t), 's')
