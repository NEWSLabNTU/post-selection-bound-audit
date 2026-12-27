from pathlib import Path
X = Path(__file__).resolve().parent


def change(name, *pairs):
    p = X / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:60])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


change('pull133.py', ("plan['tar_target'] % target if 'tar_target' in plan else str(target)", "str(target)"))
change('try_transfer.py', ("os.environ['PATH'] = GIT.replace('/', '\\\\') + '\\\\usr\\\\bin;' + os.environ['PATH']\n", ""),
       ("wait_s=60, keep_free_bytes=free, ledgers=items, tar_target='%s')", "wait_s=12, keep_free_bytes=free, ledgers=items)"),
       ("    p = dict(p)\n    p['tar_target'] = px(d / 'shared') + '/%s'\n", ""),
       ("    p['tar_target'] = px(d / 'shared') + '/%s'\n    (d / 'plan.json')", "    (d / 'plan.json')"),
       ("import threading\n", ""))
