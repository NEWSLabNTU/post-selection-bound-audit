import sys
p, o = sys.argv[1:]
s = open(p, encoding='utf-8').read()
R = [("""            for b in blobs:
                if k == 'date':                              # the run's own clock is written too: only dates of the data
                    ts2 = [x for t in ts for x in (t, t.replace(b'-', b'.'), t.replace(b'-', b''))]
                else:
                    ts2 = ts
                out[k] += sum(t in b for t in ts2)
    return out
""", """            for b in blobs:
                out[k] += found(k, ts, b)
    return out


def found(k, ts, b):
    if k != 'date':
        return sum(t in b for t in ts)
    n = sum(x in b for t in ts for x in (t, t.replace(b'-', b'.')))
    # digits only: eight digits inside a longer run of digits are part of a number (first version of this file counted them)
    return n + sum(re.search(rb'(?<![0-9])' + t.replace(b'-', b'') + rb'(?![0-9])', b) is not None for t in ts)


def planted(tok):
    \"\"\"Must fail: one name of each class, and a digits-only date, put into a text; each has to be counted.\"\"\"
    res = {k: found(k, ts, b'{"x": "' + ts[len(ts) // 2] + b'"}') for k, ts in tok.items()}
    res['date, digits only'] = found('date', tok['date'], b'run_' + tok['date'][3].replace(b'-', b'') + b'_x')
    return res
"""), ("tok = tokens()\nif", "tok = tokens()\ninfo['planted names found'] = planted(tok)\nres['Q-10 a planted name of every class is found'] = all(v > 0 for v in info['planted names found'].values())\nif")]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(o, 'x', encoding='utf-8', newline='\n').write(s)
