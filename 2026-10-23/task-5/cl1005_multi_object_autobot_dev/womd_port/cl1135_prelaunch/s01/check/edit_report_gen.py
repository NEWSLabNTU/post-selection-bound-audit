p = 'check/make_report_s.py'
t = open(p, encoding='utf-8').read()
for a, b in [("body = body.replace('{{NOW}}', datetime.datetime.now().strftime('%Y-%m-%d %H:%M'))\n", ''), ("import datetime\n", "import re\n"),
             ("for t, n, h in DEP:\n    line(t, CH, h)\n", "for t, n, h in DEP:\n    line(t, CH, h)\n    sha(t + 'p', C + n if n != 'env.sh' else ENV)\n    assert tags[t + 'p'] == h, n\n"),
             ("`%s` | `%s` | [%s] |' % (n, h, t) for t, n, h in DEP)", "`%s` | `%s` | [%s][%sp] |' % (n, h, t, t) for t, n, h in DEP)"),
             ("text = body +", "new = {}                                              # the gate reads tags made of digits only\nfor c in claims:\n    new[c.split(' ')[0]] = 'C%02d' % (len(new) + 1)\nclaims = [new[c.split(' ')[0]] + c[len(c.split(' ')[0]):] for c in claims]\nused = set(re.findall(r'\\[(C\\w+)\\]', body))\nprint('tags without claim', used - set(new), '; claims without tag', set(new) - used)\nbody = re.sub(r'\\[(C\\w+)\\]', lambda m: '[%s]' % new[m.group(1)], body)\ntext = body +")]:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
