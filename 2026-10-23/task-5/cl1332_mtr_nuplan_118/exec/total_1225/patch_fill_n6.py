from pathlib import Path
p = Path('make_fill.py')
s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)
sub("放行件写于 21:40；正式账 21:50:56 起跑 [C67]，证书账排在它后面。'", "放行件写于 21:40；正式账 21:50:56 起跑 [C67]，01:20:54 跑完，2,563,170 个动作一个不缺 [C68][C69]。证书账接着用两张卡在跑 [C70]。{S08_NOW}'")
sub("        F['S08_LINE'] = '", """        FE = R / 'score_gates_lookc_prod08_formal_end_01.txt'
        out('C68', FE, r'^2026-12-26T01:20:54\\+08:00 end prod_formal_s08 rc 0$')
        out('C69', FE, r'^RESULT ."actions": 2563170, .*"complete": true, .*"job": "prod_formal_s08", .*"labels_read": false, .*"missing": 0, .*"seconds": 12594\\.9, ')
        out('C70', FE, r'^."event": "second_card", "free": true, ')
        F['S08_LINE'] = '""")
sub("F['_todo'] = todo\n", """
# ---- the item at the N6 start (walk only): seconds with 4 workers on every ninth development window, scaled by the number of actions
NL, ACTIONS = REC / 'n6.log', 4975485
nt = lines(NL) if NL.is_file() else []
if any(x == 'RESULT PASS' for x in nt):
    sec = [[float(v) for v in m.group(1).split()] for x in nt for m in [re.search(r' FACT item seconds, 4 workers: ([0-9. ]+); ', x)] if m][0]
    act = [int(m.group(1)) for x in nt for m in [re.search(r' FACT 324 windows, ([0-9]+) actions, ', x)] if m][0]
    pick = lambda pat: [m.groups() for x in nt for m in [re.search(pat, x)] if m][0]
    z, w = pick(r' PASS S6 without an N6 step the group .* ([0-9]+) of ([0-9]+) windows$'), pick(r' PASS S6 must fail: .* seen in ([0-9]+) of ([0-9]+) windows$')
    assert len(sec) == 6 and z[0] == z[1] and w[0] == w[1]
    up = lambda v: '%.1f' % (int(v * 10) / 10 + 0.1)          # rounded upward
    F.update(N6_MIN=up(sum(sec) / 2 * ACTIONS / act / 60), N6_MIN6=up(sum(sec) * ACTIONS / act / 60), N6_ZERO='%s 个不出手的窗次全部相同' % z[0], N6_WRONG='%s' % w[0])
else:
    todo.append('n6')
F['_todo'] = todo
""")
p.write_bytes(s.encode('utf-8'))
