from pathlib import Path
for n in ('watch/test_watch41.py','records/edits/e43_test_watch.py'):
    p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')/n; t=p.read_text('utf-8')
    i=t.index("    x['at'] = json.loads((r / 'admin/START_20261006_01.json')"); j=t.index('\n',i)+1
    t=t[:i]+t[j:]
    a="        x['argv'] = x['argv'][:-1] + [x['argv'][-1], tail] if x['argv'][-1] != tail else x['argv']\n"; assert t.count(a)==1
    t=t.replace(a,"        x['argv'].append(tail)\n"); p.write_text(t,'utf-8',newline='\n')
